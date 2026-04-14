from fastapi import HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models.user import User
from app.security import verify_password, AuthTokens
from pydantic import EmailStr
from sqlalchemy import select
import jwt

async def login(email: EmailStr, password: str, db: AsyncSession = Depends(get_db)):

    user = await db.scalar(
        select(User).where(User.email == email)
    )

    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is inactive")
    return AuthTokens.create_token_pair(user.id)

async def refresh(token: str):
    return AuthTokens.refresh_token(token)


# async def logout(token: str):
#     jwt.B