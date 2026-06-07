import asyncio
import sys
import os

# Add the project root to path so we can import modules
sys.path.append(os.getcwd())

from src.config.database import AsyncSessionLocal
from src.database.models.user import User, UserRole
from src.core.security import get_password_hash
from sqlalchemy.future import select

async def create_admin():
    print("--- RideFlow Admin Creator ---")
    email = input("Enter admin email: ")
    password = input("Enter admin password: ")
    full_name = input("Enter full name: ")

    async with AsyncSessionLocal() as session:
        # Check if user already exists
        result = await session.execute(select(User).where(User.email == email))
        existing = result.scalars().first()
        
        if existing:
            print(f"Error: User with email {email} already exists.")
            return

        admin_user = User(
            email=email,
            hashed_password=get_password_hash(password),
            full_name=full_name,
            role=UserRole.ADMIN,
            is_active=True
        )
        
        session.add(admin_user)
        await session.commit()
        print(f"Successfully created Admin: {full_name} ({email})")

if __name__ == "__main__":
    asyncio.run(create_admin())
