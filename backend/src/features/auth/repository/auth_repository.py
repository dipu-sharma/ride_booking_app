from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.database.models.user import User
from src.core.base.repository import BaseRepository

class UserRepository(BaseRepository[User]):
    def __init__(self, db: AsyncSession):
        super().__init__(User, db)

    async def get_by_email(self, email: str) -> User:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalars().first()
