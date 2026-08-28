from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class ResumeAnalysis(Base):
    __tablename__ = "resume_analyses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id"),
        nullable=False,
        unique=True,
    )

    skills: Mapped[list] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )

    impact_statements: Mapped[list] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )

    experience_years: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    seniority: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    analysis_version: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="0.2.0",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )