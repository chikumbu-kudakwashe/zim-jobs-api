from pydantic import BaseModel, ConfigDict
from uuid import UUID

class CandidateBase(BaseModel):
    full_name: str
    phone: str
    city: str
    cv_url: str | None = None
    skills: str

class CandidateCreate(CandidateBase):
    user_id: UUID

class CandidateResponse(CandidateBase):
    id: UUID
    user_id: UUID
    province: str
    created_at: str
    updated_at: str

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "user_id": "550e8400-e29b-41d4-a716-446655440000",
                "full_name": "Chaminuka Mupunga",
                "phone": "+263 77 123 4567",
                "city": "Harare",
                "province": "Harare",
                "cv_url": "https://www.example.com/cv/chaminuka_mupunga.pdf",
                "skills": "Python, FastAPI, SQLAlchemy, Docker",
                "created_at": "2023-10-01T12:00:00",
                "updated_at": "2023-10-01T12:00:00"
            }
        }
    )