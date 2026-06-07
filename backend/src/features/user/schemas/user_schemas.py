from pydantic import BaseModel
from typing import Optional, List
from src.features.auth.schemas.auth_schemas import User

class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    phone_number: Optional[str] = None

class DriverStatusUpdate(BaseModel):
    is_available: bool
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None
