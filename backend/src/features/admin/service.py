from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func
from sqlalchemy.future import select
from src.database.models.user import User
from src.database.models.ride import Ride

class AdminService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_system_stats(self):
        # Total counts
        user_count = await self.db.execute(select(func.count(User.id)))
        ride_count = await self.db.execute(select(func.count(Ride.id)))
        
        # Revenue analysis
        revenue = await self.db.execute(select(func.sum(Ride.fare)))
        
        return {
            "total_users": user_count.scalar(),
            "total_rides": ride_count.scalar(),
            "total_revenue": revenue.scalar() or 0,
            "system_health": "operational"
        }

    async def get_all_rides(self, skip: int = 0, limit: int = 50):
        result = await self.db.execute(select(Ride).offset(skip).limit(limit))
        return result.scalars().all()
