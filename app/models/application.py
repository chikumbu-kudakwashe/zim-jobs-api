from ..database import Base
from sqlalchemy import ForeignKey, func, String, Text, UniqueConstraint
from datetime import datetime
import uuid
from sqlalchemy.orm import Mapped, mapped_column

class Application(Base):
    __tablename__ = "applications"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        index=True,
        default=uuid.uuid4
    )
    
    
    candidate_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("candidates.id", ondelete="CASCADE"),
        index=True
    )
    
    job_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"),
        index=True
    )

    cover_letter: Mapped[str] = mapped_column(Text, nullable=True)
    
    # e.g., 'Applied', 'Reviewed', 'Interviewing', 'Rejected', 'Hired'
    status: Mapped[str] = mapped_column(String(50), server_default="Applied")

    applied_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now()
    )

    # DATABASE CONSTRAINT: Prevents a candidate from applying to the same job twice
    __table_args__ = (
        UniqueConstraint('candidate_id', 'job_id', name='_candidate_job_uc'),
    )
