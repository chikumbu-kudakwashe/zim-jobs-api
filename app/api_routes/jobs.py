from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.timeutil import utcnow
from app.dependencies import get_current_company
from app.models.application import Application
from app.models.company import Company
from app.models.job import Job
from app.schemas.application import ApplicationResponse
from app.schemas.job import JobCreate, JobPage, JobResponse, JobUpdate

jobs_router = APIRouter(tags=["Jobs"])


def _is_public(job: Job) -> bool:
    return job.status == "Open" and (job.expires_at is None or job.expires_at > utcnow())


async def _own_job(job_id: UUID, db: AsyncSession, company: Company) -> Job:
    job = await db.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    if job.company_id != company.id:
        raise HTTPException(status_code=403, detail="Not your job")
    return job


@jobs_router.get(
    "",
    response_model=JobPage,
    summary="Search jobs",
    description="Public search over open, unexpired jobs with filtering and pagination.",
)
async def list_jobs(
    db: AsyncSession = Depends(get_db),
    q: str | None = Query(None, description="Match in title or description"),
    city: str | None = None,
    province: str | None = None,
    industry: str | None = None,
    job_type: str | None = None,
    salary_min: int | None = Query(None, ge=0, description="Jobs paying at least this much"),
    salary_max: int | None = Query(None, ge=0, description="Jobs paying at most this much"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    conditions = [
        Job.status == "Open",
        or_(Job.expires_at.is_(None), Job.expires_at > utcnow()),
    ]
    if q:
        like = f"%{q.lower()}%"
        conditions.append(
            or_(func.lower(Job.title).like(like), func.lower(Job.description).like(like))
        )
    for column, value in (
        (Job.city, city),
        (Job.province, province),
        (Job.industry, industry),
        (Job.job_type, job_type),
    ):
        if value:
            conditions.append(func.lower(column) == value.lower())
    if salary_min is not None:
        conditions.append(Job.salary_max >= salary_min)
    if salary_max is not None:
        conditions.append(Job.salary_min <= salary_max)

    total = await db.scalar(select(func.count()).select_from(Job).where(*conditions))
    rows = await db.scalars(
        select(Job)
        .where(*conditions)
        .order_by(Job.created_at.desc(), Job.id)
        .limit(limit)
        .offset(offset)
    )
    return JobPage(items=list(rows), total=total or 0, limit=limit, offset=offset)


@jobs_router.post("", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_job(
    data: JobCreate,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    job = Job(**data.model_dump(), company_id=company.id)
    db.add(job)
    await db.commit()
    await db.refresh(job)
    return job


@jobs_router.get("/mine", response_model=list[JobResponse], summary="My company's jobs")
async def list_my_jobs(
    db: AsyncSession = Depends(get_db), company: Company = Depends(get_current_company)
):
    rows = await db.scalars(
        select(Job).where(Job.company_id == company.id).order_by(Job.created_at.desc())
    )
    return list(rows)


@jobs_router.get("/{job_id}", response_model=JobResponse)
async def read_job(job_id: UUID, db: AsyncSession = Depends(get_db)):
    job = await db.get(Job, job_id)
    if not job or not _is_public(job):
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@jobs_router.put("/{job_id}", response_model=JobResponse)
async def update_job(
    job_id: UUID,
    data: JobUpdate,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    job = await _own_job(job_id, db, company)
    changes = data.model_dump(exclude_unset=True)
    for field, value in changes.items():
        if value is None and field not in ("salary_min", "salary_max", "expires_at"):
            continue
        setattr(job, field, value)
    if job.salary_min is not None and job.salary_max is not None and job.salary_min > job.salary_max:
        raise HTTPException(status_code=422, detail="salary_min cannot exceed salary_max")
    await db.commit()
    await db.refresh(job)
    return job


@jobs_router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    job = await _own_job(job_id, db, company)
    await db.delete(job)
    await db.commit()


@jobs_router.get(
    "/{job_id}/applications",
    response_model=list[ApplicationResponse],
    summary="Applications received for one of your jobs",
)
async def list_job_applications(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    await _own_job(job_id, db, company)
    rows = await db.scalars(
        select(Application)
        .where(Application.job_id == job_id)
        .order_by(Application.applied_at.desc())
    )
    return list(rows)
