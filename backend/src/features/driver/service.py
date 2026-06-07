from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.database.models.vehicle import Vehicle
from src.features.driver.schemas.driver_schemas import VehicleCreate
from fastapi import HTTPException, status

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
