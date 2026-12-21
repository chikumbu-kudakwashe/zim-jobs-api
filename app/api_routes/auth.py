from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.schemas.user import AccessToken, LoginRequest, RefreshRequest, TokenPair
from app.security import AuthTokens, verify_password

auth_router = APIRouter(tags=["Auth"])


@auth_router.post(
    "/login",
    response_model=TokenPair,
    summary="Login",
    description="Login with email and password; returns access and refresh tokens.",
)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    user = await db.scalar(select(User).where(User.email == data.email.lower()))
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is inactive")
    return AuthTokens.create_token_pair(user.id)


@auth_router.post(
    "/refresh", response_model=AccessToken, summary="Refresh access token"
)
async def refresh(data: RefreshRequest):
    return AuthTokens.refresh_token(data.refresh_token)
