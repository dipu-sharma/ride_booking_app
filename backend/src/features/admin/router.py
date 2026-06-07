from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.database import get_db
from src.features.admin.service import AdminService
from src.core.dependencies import get_current_user_id
from src.database.models.user import User, UserRole

router = APIRouter()

async def verify_admin(user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    from src.features.user.service import UserService
    user = await UserService(db).get_profile(user_id)
    if user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

@router.get("/stats")
async def get_stats(db: AsyncSession = Depends(get_db), admin = Depends(verify_admin)):
    return await AdminService(db).get_system_stats()

@router.get("/all-rides")
async def get_all_rides(db: AsyncSession = Depends(get_db), admin = Depends(verify_admin)):
    return await AdminService(db).get_all_rides()
