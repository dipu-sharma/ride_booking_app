from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.database import get_db
from src.features.ride.service import RideService
from src.features.ride.schemas.ride_schemas import RideCreate, RideResponse
from typing import List

from src.core.dependencies import get_current_user_id

router = APIRouter()

@router.post("/", response_model=RideResponse)
async def request_ride(
    ride_in: RideCreate,
    rider_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).create_ride(rider_id, ride_in)

@router.post("/{ride_id}/accept", response_model=RideResponse)
async def accept_ride(
    ride_id: int,
    driver_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).accept_ride(ride_id, driver_id)

from pydantic import BaseModel
class RideStartRequest(BaseModel):
    otp: str

@router.post("/{ride_id}/start", response_model=RideResponse)
async def start_ride(
    ride_id: int,
    request: RideStartRequest,
    driver_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).start_ride(ride_id, driver_id, request.otp)

@router.post("/{ride_id}/complete", response_model=RideResponse)
async def complete_ride(
    ride_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).complete_ride(ride_id)

@router.get("/available-for-driver", response_model=List[RideResponse])
async def get_available_rides(
    driver_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).get_available_rides_for_driver(driver_id)

@router.get("/{ride_id}", response_model=RideResponse)
async def get_ride(
    ride_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await RideService(db).get_ride_details(ride_id)
