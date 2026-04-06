from ..database import Base
from sqlalchemy import ForeignKey, func, String, Text
from datetime import datetime
import uuid
from sqlalchemy.orm import Mapped, mapped_column

class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        index=True,
        default=uuid.uuid4
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True, 
        index=True
    )
    
    full_name: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str] = mapped_column(String(20)) 
    
    city: Mapped[str] = mapped_column(index=True)
    province: Mapped[str] = mapped_column(index=True)
    
    cv_url: Mapped[str | None] = mapped_column(nullable=True) 
    
    skills: Mapped[str] = mapped_column(Text) 
    
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now()
    )
