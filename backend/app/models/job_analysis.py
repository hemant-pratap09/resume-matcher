from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class JobAnalysis(Base):
    __tablename__ = "job_analyses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey("jobs.id"),
        nullable=False,
        unique=True,
    )

    required_skills: Mapped[list] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )

    preferred_skills: Mapped[list] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )

    seniority: Mapped[str | None] = mapped_column(
        nullable=True,
    )

    required_experience_years: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    analysis_version: Mapped[str] = mapped_column(
        nullable=False,
        default="0.1.0",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )