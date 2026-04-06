from fastapi import HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..schemas.user import UserCreate
from sqlalchemy import select
from ..models.user import User
from ..security import get_password_hash

async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    
    existing_user = await db.scalar(
        select(User).where(User.email == user_data.email)
    )
    
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    user_dict = user_data.model_dump()
   
    plain_password = user_dict.pop("password") 
    user_dict["hashed_password"] = get_password_hash(plain_password)
    
    new_user = User(**user_dict)
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return new_user




