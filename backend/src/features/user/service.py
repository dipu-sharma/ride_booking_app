from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from src.features.user.repository.user_repository import UserDomainRepository
from src.features.user.schemas.user_schemas import UserProfileUpdate, DriverStatusUpdate
from src.database.models.user import User

class UserService:
    def __init__(self, db: AsyncSession):
        self.repository = UserDomainRepository(db)

    async def get_profile(self, user_id: int) -> User:
        user = await self.repository.get(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    async def update_profile(self, user_id: int, profile_data: UserProfileUpdate) -> User:
        user = await self.get_profile(user_id)
        update_data = profile_data.dict(exclude_unset=True)
        return await self.repository.update(user_id, **update_data)

    async def update_driver_status(self, user_id: int, status_data: DriverStatusUpdate) -> User:
        user = await self.get_profile(user_id)
        if user.role.value != "driver":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User is not a driver")
        
        update_data = status_data.dict(exclude_unset=True)
        return await self.repository.update(user_id, **update_data)
