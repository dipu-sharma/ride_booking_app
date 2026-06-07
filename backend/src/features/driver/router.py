from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.database import get_db
from src.features.driver.service import DriverService
from src.features.driver.schemas.driver_schemas import VehicleCreate, VehicleResponse
from src.core.dependencies import get_current_user_id

router = APIRouter()

@router.post("/vehicle", response_model=VehicleResponse)
async def add_vehicle(
    vehicle_in: VehicleCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await DriverService(db).add_vehicle(user_id, vehicle_in)

@router.get("/vehicle", response_model=VehicleResponse)
async def get_my_vehicle(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await DriverService(db).get_my_vehicle(user_id)
