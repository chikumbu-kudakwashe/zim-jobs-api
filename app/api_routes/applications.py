from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.timeutil import utcnow
from app.dependencies import get_current_candidate, get_current_company
from app.models.application import Application
from app.models.candidate import Candidate
from app.models.company import Company
from app.models.job import Job
from app.schemas.application import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationStatusUpdate,
)
from datetime import datetime

applications_router = APIRouter(tags=["Applications"])


@applications_router.post(
    "", response_model=ApplicationResponse, status_code=status.HTTP_201_CREATED
)
async def apply_to_job(
    data: ApplicationCreate,
    db: AsyncSession = Depends(get_db),
    candidate: Candidate = Depends(get_current_candidate),
):
    job = await db.get(Job, data.job_id)
    if (
        not job
        or job.status != "Open"
        or (job.expires_at is not None and job.expires_at <= utcnow())
    ):
        raise HTTPException(status_code=404, detail="Job not found or not open")
    application = Application(
        candidate_id=candidate.id, job_id=job.id, cover_letter=data.cover_letter
    )
    db.add(application)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="You already applied to this job")
    await db.refresh(application)
    return application


@applications_router.get("/me", response_model=list[ApplicationResponse])
async def my_applications(
    db: AsyncSession = Depends(get_db),
    candidate: Candidate = Depends(get_current_candidate),
):
    rows = await db.scalars(
        select(Application)
        .where(Application.candidate_id == candidate.id)
        .order_by(Application.applied_at.desc())
    )
    return list(rows)


@applications_router.patch(
    "/{application_id}/status",
    response_model=ApplicationResponse,
    summary="Update an application's status (job owner only)",
)
async def update_application_status(
    application_id: UUID,
    data: ApplicationStatusUpdate,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    application = await db.get(Application, application_id)
    job = await db.get(Job, application.job_id) if application else None
    if not application or job.company_id != company.id:
        raise HTTPException(status_code=404, detail="Application not found")
    application.status = data.status
    await db.commit()
    await db.refresh(application)
    return application
