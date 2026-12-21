from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_candidate, require_candidate
from app.models.candidate import Candidate
from app.models.user import User
from app.schemas.candidate import CandidateCreate, CandidateResponse, CandidateUpdate

candidates_router = APIRouter(tags=["Candidates"])


@candidates_router.post(
    "/me", response_model=CandidateResponse, status_code=status.HTTP_201_CREATED
)
async def create_candidate_profile(
    data: CandidateCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_candidate),
):
    if await db.scalar(select(Candidate).where(Candidate.user_id == user.id)):
        raise HTTPException(status_code=400, detail="Candidate profile already exists")
    candidate = Candidate(**data.model_dump(), user_id=user.id)
    db.add(candidate)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Candidate profile already exists")
    await db.refresh(candidate)
    return candidate


@candidates_router.get("/me", response_model=CandidateResponse)
async def read_candidate_profile(candidate: Candidate = Depends(get_current_candidate)):
    return candidate


@candidates_router.put("/me", response_model=CandidateResponse)
async def update_candidate_profile(
    data: CandidateUpdate,
    db: AsyncSession = Depends(get_db),
    candidate: Candidate = Depends(get_current_candidate),
):
    for field, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(candidate, field, value)
    await db.commit()
    await db.refresh(candidate)
    return candidate
