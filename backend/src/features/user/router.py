from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.database import get_db
from src.features.user.service import UserService
from src.features.user.schemas.user_schemas import UserProfileUpdate, DriverStatusUpdate
from src.features.auth.schemas.auth_schemas import User

from src.core.dependencies import get_current_user_id

router = APIRouter()

@router.get("/me", response_model=User)
async def get_my_profile(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await UserService(db).get_profile(user_id)

@router.patch("/me", response_model=User)
async def update_my_profile(
    profile_data: UserProfileUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await UserService(db).update_profile(user_id, profile_data)

@router.post("/driver/status", response_model=User)
async def update_status(
    status_data: DriverStatusUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await UserService(db).update_driver_status(user_id, status_data)
