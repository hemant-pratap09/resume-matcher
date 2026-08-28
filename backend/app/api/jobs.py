from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.job import Job
from app.models.job_analysis import JobAnalysis
from app.schemas.job import JobCreate, JobResponse
from app.services.job_analyzer import analyze_job


router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_job(
    job_data: JobCreate,
    db: Session = Depends(get_db),
):
    analysis = analyze_job(job_data.description)

    job = Job(
        title=job_data.title,
        description=job_data.description,
        seniority=analysis["seniority"],
        required_experience_years=analysis[
            "required_experience_years"
        ],
    )

    db.add(job)
    db.flush()

    job_analysis = JobAnalysis(
        job_id=job.id,
        required_skills=analysis["required_skills"],
        preferred_skills=analysis["preferred_skills"],
        seniority=analysis["seniority"],
        required_experience_years=analysis[
            "required_experience_years"
        ],
        analysis_version="0.1.0",
    )

    db.add(job_analysis)

    db.commit()
    db.refresh(job)

    return job