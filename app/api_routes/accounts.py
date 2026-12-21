from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.security import get_password_hash

accounts_router = APIRouter(tags=["Accounts"])


@accounts_router.post(
    "/create",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create User",
    description="Register a new candidate or company user and hash their password.",
)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    email = user_data.email.lower()
    if await db.scalar(select(User).where(User.email == email)):
        raise HTTPException(status_code=400, detail="User already exists")

    user = User(
        email=email,
        hashed_password=get_password_hash(user_data.password),
        role=user_data.role,
    )
    db.add(user)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="User already exists")
    await db.refresh(user)
    return user


@accounts_router.get("/me", response_model=UserResponse, summary="Current user")
async def read_me(user: User = Depends(get_current_user)):
    return user
