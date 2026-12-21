from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_company, require_company
from app.models.company import Company
from app.models.user import User
from app.schemas.company import CompanyCreate, CompanyResponse, CompanyUpdate

companies_router = APIRouter(tags=["Companies"])

_CONFLICT = "Company profile already exists or the company name is taken"


@companies_router.post(
    "/me", response_model=CompanyResponse, status_code=status.HTTP_201_CREATED
)
async def create_company_profile(
    data: CompanyCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_company),
):
    if await db.scalar(select(Company).where(Company.user_id == user.id)):
        raise HTTPException(status_code=400, detail=_CONFLICT)
    company = Company(**data.model_dump(), user_id=user.id)
    db.add(company)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail=_CONFLICT)
    await db.refresh(company)
    return company


@companies_router.get("/me", response_model=CompanyResponse)
async def read_company_profile(company: Company = Depends(get_current_company)):
    return company


@companies_router.put("/me", response_model=CompanyResponse)
async def update_company_profile(
    data: CompanyUpdate,
    db: AsyncSession = Depends(get_db),
    company: Company = Depends(get_current_company),
):
    for field, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(company, field, value)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail=_CONFLICT)
    await db.refresh(company)
    return company


@companies_router.get("/{company_id}", response_model=CompanyResponse)
async def read_company(company_id: UUID, db: AsyncSession = Depends(get_db)):
    company = await db.get(Company, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
