from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.database.models.user import User, UserRole
from src.core.base.repository import BaseRepository
from typing import List

class UserDomainRepository(BaseRepository[User]):
    def __init__(self, db: AsyncSession):
        super().__init__(User, db)

    async def get_available_drivers(self) -> List[User]:
        result = await self.db.execute(
            select(User).where(
                User.role == UserRole.DRIVER,
                User.is_available == True,
                User.is_active == True
            )
        )
        return result.scalars().all()
