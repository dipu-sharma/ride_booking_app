from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
import logging
from src.features.auth.repository.auth_repository import UserRepository
from src.features.auth.schemas.auth_schemas import UserCreate, Token
from src.database.models.user import User, UserRole
from src.core.security import get_password_hash, verify_password, create_access_token

class AuthService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def signup(self, user_in: UserCreate) -> User:
        logging.info(f"Attempting signup for email: {user_in.email}")
        # Business validation: Prevent self-registration as ADMIN
        if user_in.role == UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot register as an administrator through this endpoint."
            )

        existing_user = await self.repository.get_by_email(user_in.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists."
            )
        
        user_obj = User(
            email=user_in.email,
            hashed_password=get_password_hash(user_in.password),
            full_name=user_in.full_name,
            phone_number=user_in.phone_number,
            role=user_in.role
        )
        return await self.repository.create(user_obj)

    async def login(self, email: str, password: str) -> Token:
        logging.info(f"Attempting login for email: {email}")
        user = await self.repository.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Incorrect email or password"
            )
        
        return Token(
            access_token=create_access_token(user.id),
            token_type="bearer"
        )
