from ..database import Base
from sqlalchemy import ForeignKey, func, String, Text
from datetime import datetime
import uuid
from sqlalchemy.orm import Mapped, mapped_column

class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        index=True,
        default=uuid.uuid4
    )
    company_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("companies.id", ondelete="CASCADE"),
        index=True
    )
    
    title: Mapped[str] = mapped_column(String(255), index=True)
    
    description: Mapped[str] = mapped_column(Text) 
    
    industry: Mapped[str] = mapped_column(index=True)
    city: Mapped[str] = mapped_column(index=True) 
    province: Mapped[str] = mapped_column(index=True)
    
    
    job_type: Mapped[str] 
    
    
    salary_min: Mapped[int | None] = mapped_column(nullable=True)
    salary_max: Mapped[int | None] = mapped_column(nullable=True)
    
   
    currency: Mapped[str] = mapped_column(server_default="USD")
    
    # e.g., 'Open', 'Closed', 'Draft'
    status: Mapped[str] = mapped_column(server_default="Open")
    
    expires_at: Mapped[datetime | None] = mapped_column(nullable=True)
    
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now()
    )
