from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class CandidateBase(BaseModel):
    full_name: str
    phone: str
    city: str
    province: str
    cv_url: str | None = None
    skills: str


class CandidateCreate(CandidateBase):
    pass


class CandidateUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    city: str | None = None
    province: str | None = None
    cv_url: str | None = None
    skills: str | None = None


class CandidateResponse(CandidateBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
