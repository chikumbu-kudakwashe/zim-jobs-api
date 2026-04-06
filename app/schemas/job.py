from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from uuid import UUID

class JobBase(BaseModel):
    title: str
    description: str
    industry: str
    city: str
    province: str
    job_type: str
    salary_min: int | None = None
    salary_max: int | None = None
    currency: str = "USD"
    expires_at: datetime | None = None

class JobCreate(JobBase):
    company_id: UUID

class JobResponse(JobBase):
    id: UUID
    company_id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "company_id": "550e8400-e29b-41d4-a716-446655440000",
                "title": "Software Engineer",
                "description": "We are looking for a skilled Software Engineer to join our team.",
                "industry": "Technology",
                "city": "Harare",
                "province": "Hre",
                "job_type": "Full-time",
                "salary_min": 60000,
                "salary_max": 120000,
                "currency": "USD",
                "status": "Open",
                "created_at": "2023-10-01T12:00:00",
                "updated_at": "2023-10-01T12:00:00"
            }
        }
    )