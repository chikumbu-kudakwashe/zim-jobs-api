from ..database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
import uuid
from datetime import datetime
from sqlalchemy import ForeignKey, String, func

class Company(Base): 
    __tablename__ = "companies"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        index=True,
        default=uuid.uuid4    
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True
    )
    name: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True 
    )
    industry: Mapped[str]
    province: Mapped[str] 
    website: Mapped[str | None] = mapped_column(nullable=True)
    
    is_verified: Mapped[bool] = mapped_column(
        default=False
    )
    
    
    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now() 
    )
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now()
    )

    # Optional: Add relationship back to User
    # user: Mapped["User"] = relationship(back_populates="company")
