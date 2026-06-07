from pydantic import BaseModel
from typing import Optional, List
from src.database.models.user import UserRole

class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    phone_number: Optional[str] = None

class DriverStatusUpdate(BaseModel):
    is_available: bool
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str] = None
    phone_number: Optional[str] = None
    role: UserRole
    is_active: bool
    is_available: bool
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None

    class Config:
        from_attributes = True
