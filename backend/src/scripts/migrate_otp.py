import asyncio
from sqlalchemy import text
from src.config.database import engine

async def migrate_otp():
    async with engine.begin() as conn:
        print("Adding otp column to rides table...")
        try:
            await conn.execute(text("ALTER TABLE rides ADD COLUMN otp VARCHAR;"))
            print("otp column added successfully.")
        except Exception as e:
            if "already exists" in str(e):
                print("otp column already exists.")
            else:
                print(f"Error adding otp column: {e}")

if __name__ == "__main__":
    asyncio.run(migrate_otp())
