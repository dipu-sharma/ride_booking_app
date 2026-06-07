from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.config.database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer, ForeignKey("users.id"), unique=True)
    type = Column(String) # e.g. BIKE, AUTO, CAR
    make = Column(String) 
    model = Column(String) # e.g. Camry
    year = Column(Integer)
    license_plate = Column(String, unique=True)
    color = Column(String)

    driver = relationship("User", back_populates="vehicle")
