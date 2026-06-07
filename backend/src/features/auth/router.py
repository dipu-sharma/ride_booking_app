from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.database import get_db
from src.features.auth.service import AuthService
from src.features.auth.schemas.auth_schemas import User, UserCreate, Token

router = APIRouter()

@router.post("/signup", response_model=User)
async def signup(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    return await AuthService(db).signup(user_in)

@router.post("/login", response_model=Token)
async def login(
    db: AsyncSession = Depends(get_db), 
    form_data: OAuth2PasswordRequestForm = Depends()
):
    return await AuthService(db).login(form_data.username, form_data.password)
