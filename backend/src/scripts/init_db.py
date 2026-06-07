import asyncio
from src.config.database import engine, Base
from src.database.models.user import User
from src.database.models.ride import Ride
from src.database.models.vehicle import Vehicle

async def init_db():
    async with engine.begin() as conn:
        # Import models here to ensure they are registered with Base.metadata
        print("Creating tables...")
        await conn.run_sync(Base.metadata.create_all)
        print("Tables created successfully.")

if __name__ == "__main__":
    asyncio.run(init_db())
