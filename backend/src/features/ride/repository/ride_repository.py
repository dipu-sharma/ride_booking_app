from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.database.models.ride import Ride, RideStatus
from src.core.base.repository import BaseRepository
from typing import List

class RideRepository(BaseRepository[Ride]):
    def __init__(self, db: AsyncSession):
        super().__init__(Ride, db)

    async def get_by_rider(self, rider_id: int) -> List[Ride]:
        result = await self.db.execute(select(Ride).where(Ride.rider_id == rider_id))
        return result.scalars().all()

    async def get_active_rides_for_driver(self, driver_id: int) -> List[Ride]:
        result = await self.db.execute(
            select(Ride).where(
                Ride.driver_id == driver_id,
                Ride.status.in_([RideStatus.ACCEPTED, RideStatus.ARRIVED, RideStatus.IN_PROGRESS])
            )
        )
        return result.scalars().all()

    async def get_available_rides(self) -> List[Ride]:
        result = await self.db.execute(
            select(Ride).where(Ride.status == RideStatus.REQUESTED)
        )
        return result.scalars().all()
