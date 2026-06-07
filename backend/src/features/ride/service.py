from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from src.features.ride.repository.ride_repository import RideRepository
from src.features.ride.schemas.ride_schemas import RideCreate, RideUpdate
from src.database.models.ride import Ride, RideStatus
from src.core.kafka_producer import kafka_producer
from datetime import datetime
import math

class RideService:
    def __init__(self, db: AsyncSession):
        self.repository = RideRepository(db)

    async def create_ride(self, rider_id: int, ride_in: RideCreate) -> Ride:
        # Business logic: Calculate estimated fare (dummy logic for now)
        distance = math.sqrt(
            (ride_in.pickup_lat - ride_in.dropoff_lat)**2 + 
            (ride_in.pickup_lng - ride_in.dropoff_lng)**2
        )
        estimated_fare = round(distance * 100, 2) # $100 per unit distance

        ride_obj = Ride(
            **ride_in.dict(),
            rider_id=rider_id,
            status=RideStatus.REQUESTED,
            fare=estimated_fare
        )
        
        db_ride = await self.repository.create(ride_obj)
        
        # Trigger Kafka event to notify nearby drivers
        await kafka_producer.send_event("ride_requested", {
            "ride_id": db_ride.id,
            "rider_id": rider_id,
            "pickup": {"lat": db_ride.pickup_lat, "lng": db_ride.pickup_lng},
            "fare": db_ride.fare
        })
        
        return db_ride

    async def accept_ride(self, ride_id: int, driver_id: int) -> Ride:
        ride = await self.repository.get(ride_id)
        if not ride:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ride not found")
        
        if ride.status != RideStatus.REQUESTED:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ride is no longer available")
        
        return await self.repository.update(
            ride_id, 
            driver_id=driver_id, 
            status=RideStatus.ACCEPTED,
            started_at=datetime.utcnow()
        )

    async def complete_ride(self, ride_id: int) -> Ride:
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
