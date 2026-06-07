from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.database.models.vehicle import Vehicle
from src.database.models.user import User, UserRole
from src.features.driver.schemas.driver_schemas import VehicleCreate
from fastapi import HTTPException, status
from src.core.geo_utils import haversine
from typing import List

class DriverService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def add_vehicle(self, driver_id: int, vehicle_in: VehicleCreate) -> Vehicle:
        # Check if vehicle already exists for this driver
        result = await self.db.execute(select(Vehicle).where(Vehicle.driver_id == driver_id))
        existing = result.scalars().first()
        if existing:
            raise HTTPException(status_code=400, detail="Driver already has a registered vehicle")

        db_vehicle = Vehicle(
            **vehicle_in.dict(),
            driver_id=driver_id
        )
        self.db.add(db_vehicle)
        await self.db.flush()
        return db_vehicle

    async def get_my_vehicle(self, driver_id: int) -> Vehicle:
        result = await self.db.execute(select(Vehicle).where(Vehicle.driver_id == driver_id))
        return result.scalars().first()

    async def get_nearby_drivers(self, lat: float, lng: float, radius_km: float = 1.0) -> List[User]:
        # Fetch all available drivers
        # In a real-world app, you would use PostGIS or a more efficient spatial query
        result = await self.db.execute(
            select(User).where(
                User.role == UserRole.DRIVER,
                User.is_available == True,
                User.current_lat.isnot(None),
                User.current_lng.isnot(None)
            )
        )
        drivers = result.scalars().all()
        
        nearby_drivers = []
        for driver in drivers:
            distance = haversine(lat, lng, driver.current_lat, driver.current_lng)
            if distance <= radius_km:
                nearby_drivers.append(driver)
        
        return nearby_drivers
