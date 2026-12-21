from fastapi import HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import uuid
import jwt
from sqlalchemy import select

from app.database import get_db
from app.models.candidate import Candidate
from app.models.company import Company
from app.models.user import User
from app.config import settings

bearer_scheme = HTTPBearer()

async def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
        db: AsyncSession = Depends(get_db)
) -> User:
    token = credentials.credentials
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    if payload.get("type") != "access":
        raise HTTPException(status_code=401, detail="Invalid token type")
    
    user_id = payload.get("sub")
    try:
        user_uuid = uuid.UUID(str(user_id))
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    user = await db.scalar(select(User).where(User.id == user_uuid))

    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is inactive")

    return user

 
async def require_company(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "company":
        raise HTTPException(status_code=403, detail="Company account required")
    return current_user
 
 
async def require_candidate(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "candidate":
        raise HTTPException(status_code=403, detail="Candidate account required")
    return current_user

async def get_current_company(
    user: User = Depends(require_company), db: AsyncSession = Depends(get_db)
) -> Company:
    company = await db.scalar(select(Company).where(Company.user_id == user.id))
    if not company:
        raise HTTPException(status_code=404, detail="Create your company profile first")
    return company


async def get_current_candidate(
    user: User = Depends(require_candidate), db: AsyncSession = Depends(get_db)
) -> Candidate:
    candidate = await db.scalar(select(Candidate).where(Candidate.user_id == user.id))
    if not candidate:
        raise HTTPException(status_code=404, detail="Create your candidate profile first")
    return candidate
