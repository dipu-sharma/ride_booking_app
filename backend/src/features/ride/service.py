from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException, status
from src.features.ride.repository.ride_repository import RideRepository
from src.features.ride.schemas.ride_schemas import RideCreate, RideUpdate
from src.database.models.ride import Ride, RideStatus
from src.database.models.user import User
from src.core.kafka_producer import kafka_producer
from src.core.geo_utils import haversine
from datetime import datetime
import math
import random
import string
from typing import List

def generate_otp(length=4):
    return ''.join(random.choices(string.digits, k=length))

class RideService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = RideRepository(db)

    async def create_ride(self, rider_id: int, ride_in: RideCreate) -> Ride:
        from src.features.driver.service import DriverService
        from src.features.ride.websocket import manager
        
        driver_service = DriverService(self.db)
        
        # Business logic: Calculate estimated fare
        distance = math.sqrt(
            (ride_in.pickup_lat - ride_in.dropoff_lat)**2 + 
            (ride_in.pickup_lng - ride_in.dropoff_lng)**2
        )
        estimated_fare = round(distance * 100, 2) 

        ride_obj = Ride(
            **ride_in.dict(),
            rider_id=rider_id,
            status=RideStatus.REQUESTED,
            fare=estimated_fare,
            otp=generate_otp()
        )
        
        db_ride = await self.repository.create(ride_obj)
        
        # 1. Notify nearby drivers via WebSocket
        nearby_drivers = await driver_service.get_nearby_drivers(
            ride_in.pickup_lat, ride_in.pickup_lng, radius_km=1.0
        )
        
        for driver in nearby_drivers:
            await manager.send_personal_message({
                "type": "new_ride_available",
                "ride_id": db_ride.id,
                "pickup_address": db_ride.pickup_address,
                "dropoff_address": db_ride.dropoff_address,
                "fare": db_ride.fare,
                "pickup": {"lat": db_ride.pickup_lat, "lng": db_ride.pickup_lng}
            }, driver.id)

        # 2. Trigger Kafka event (background/logging)
        await kafka_producer.send_event("ride_requested", {
            "ride_id": db_ride.id,
            "rider_id": rider_id,
            "pickup": {"lat": db_ride.pickup_lat, "lng": db_ride.pickup_lng},
            "fare": db_ride.fare
        })
        
        return db_ride

    async def get_available_rides_for_driver(self, driver_id: int) -> List[Ride]:
        # Get driver location
        result = await self.db.execute(select(User).where(User.id == driver_id))
        driver = result.scalars().first()
        if not driver or driver.current_lat is None:
            return []

        all_requested = await self.repository.get_available_rides()
        nearby_rides = []
        for ride in all_requested:
            dist = haversine(driver.current_lat, driver.current_lng, ride.pickup_lat, ride.pickup_lng)
            if dist <= 1.0:
                nearby_rides.append(ride)
        return nearby_rides

    async def accept_ride(self, ride_id: int, driver_id: int) -> Ride:
        ride = await self.repository.get(ride_id)
        if not ride:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ride not found")
        
        if ride.status != RideStatus.REQUESTED:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ride is no longer available")
        
        # PROXIMITY CHECK: Driver must be within 1km of pickup
        result = await self.db.execute(select(User).where(User.id == driver_id))
        driver = result.scalars().first()
        
        if not driver or driver.current_lat is None or driver.current_lng is None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Driver location not available")
        
        dist_to_pickup = haversine(driver.current_lat, driver.current_lng, ride.pickup_lat, ride.pickup_lng)
        
        if dist_to_pickup > 1.0:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail=f"Driver too far from pickup ({dist_to_pickup:.2f}km). Must be within 1km."
            )

        return await self.repository.update(
            ride_id, 
            driver_id=driver_id, 
            status=RideStatus.ACCEPTED
        )

    async def start_ride(self, ride_id: int, driver_id: int, otp: str) -> Ride:
        ride = await self.repository.get(ride_id)
        if not ride:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ride not found")
        
        if ride.driver_id != driver_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to start this ride")
            
        if ride.status != RideStatus.ACCEPTED:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ride must be accepted before starting")
            
        if ride.otp != otp:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP")
            
        return await self.repository.update(
            ride_id, 
            status=RideStatus.IN_PROGRESS,
            started_at=datetime.utcnow()
        )

    async def complete_ride(self, ride_id: int) -> Ride:
        ride = await self.repository.get(ride_id)
        if not ride:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ride not found")
        
        if ride.status != RideStatus.IN_PROGRESS:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only rides in progress can be completed")

        return await self.repository.update(
            ride_id, 
            status=RideStatus.COMPLETED,
            completed_at=datetime.utcnow()
        )
    
    async def get_ride_details(self, ride_id: int) -> Ride:
        ride = await self.repository.get(ride_id)
        if not ride:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ride not found")
        return ride
