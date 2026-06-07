from pydantic import BaseModel
from typing import Optional

class VehicleCreate(BaseModel):
    type: str # BIKE, AUTO, CAR
    make: str
    model: str
    year: int
    license_plate: str
    color: str

class VehicleResponse(VehicleCreate):
    id: int
    driver_id: int

    class Config:
        from_attributes = True
