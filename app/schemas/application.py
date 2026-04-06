from pydantic import BaseModel, ConfigDict
from uuid import UUID

class ApplicationBase(BaseModel):
    cover_letter: str | None = None

class ApplicationCreate(ApplicationBase):
    candidate_id: UUID
    job_id: UUID
    status: str = "Applied"

class ApplicationResponse(ApplicationCreate):
    applied_at: str | None = None
    updated_at: str | None = None

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "candidate_id": "550e8400-e29b-41d4-a716-446655440000",
                "job_id": "550e8400-e29b-41d4-a716-446655440000",
                "cover_letter": "I am very interested in this position and believe my skills are a great match.",
                "status": "Applied",
                "applied_at": "2023-10-01T12:00:00",
                "updated_at": "2023-10-01T12:00:00"
            }
        }
    )