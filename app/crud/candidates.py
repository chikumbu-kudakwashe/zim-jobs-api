from fastapi import HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.candidate import CandidateCreate, CandidateResponse
from app.models.candidate import Candidate
from app.models.user import User

from app.dependencies import require_candidate

async def create_candidate_profile(
    profile_data: CandidateCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_candidate)
):
    profile_dict = profile_data.model_dump()
    profile_dict.pop("user_id", None) 

    new_candidate = Candidate(
        **profile_dict,
        user_id=current_user.id
    )

    try:
        db.add(new_candidate)
        await db.commit()
        await db.refresh(new_candidate)
        return new_candidate
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=400, 
            detail="Candidate profile already exists or data is invalid."
        )

