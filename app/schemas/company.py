from pydantic import BaseModel
from uuid import UUID

class CompanyBase(BaseModel):
    name: str
    industry: str
    province: str
    website: str | None = None

class CompanyCreate(CompanyBase):
    user_id: UUID
    is_verified: bool = False

class CompanyResponse(CompanyBase):
    id: UUID
    user_id: UUID
    is_verified: bool

    class Config:
        orm_mode = True
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "user_id": "550e8400-e29b-41d4-a716-446655440000",
                "name": "LazareX",
                "industry": "Technology",
                "province": "Hre",
                "website": "https://www.lazarex.africa",
                "is_verified": True
            }
        }

