from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from src.database.models.ride import RideStatus

class RideBase(BaseModel):
    pickup_lat: float
    pickup_lng: float
    pickup_address: str
    dropoff_lat: float
    dropoff_lng: float
    dropoff_address: str

class RideCreate(RideBase):
    pass

class RideUpdate(BaseModel):
    status: RideStatus
    driver_id: Optional[int] = None

class RideResponse(RideBase):
    id: int
    rider_id: int
    driver_id: Optional[int] = None
    status: RideStatus
    fare: Optional[float] = None
    otp: Optional[str] = None
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
