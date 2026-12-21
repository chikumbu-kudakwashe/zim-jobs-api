from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from app.timeutil import to_naive_utc

JobStatus = Literal["Open", "Closed", "Draft"]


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

    _normalize_expiry = field_validator("expires_at")(to_naive_utc)

    @model_validator(mode="after")
    def _salary_range(self):
        if (
            self.salary_min is not None
            and self.salary_max is not None
            and self.salary_min > self.salary_max
        ):
            raise ValueError("salary_min cannot exceed salary_max")
        return self


class JobCreate(JobBase):
    status: JobStatus = "Open"


class JobUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    industry: str | None = None
    city: str | None = None
    province: str | None = None
    job_type: str | None = None
    salary_min: int | None = None
    salary_max: int | None = None
    currency: str | None = None
    expires_at: datetime | None = None
    status: JobStatus | None = None

    _normalize_expiry = field_validator("expires_at")(to_naive_utc)


class JobResponse(JobBase):
    id: UUID
    company_id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class JobPage(BaseModel):
    items: list[JobResponse]
    total: int
    limit: int
    offset: int
