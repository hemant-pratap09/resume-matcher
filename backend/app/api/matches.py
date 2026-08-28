from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.job import Job
from app.models.match_result import MatchResult
from app.models.resume import Resume
from app.models.resume_analysis import ResumeAnalysis
from app.models.job_analysis import JobAnalysis
from app.services.matcher import calculate_match


router = APIRouter(
    prefix="/matches",
    tags=["Matches"],
)


@router.post(
    "/{job_id}/{resume_id}",
)
def match_resume_to_job(
    job_id: int,
    resume_id: int,
    db: Session = Depends(get_db),
):
    job = db.get(Job, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found.",
        )

    resume = db.get(Resume, resume_id)

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )

    job_analysis = (
        db.query(JobAnalysis)
        .filter(JobAnalysis.job_id == job_id)
        .first()
    )

    if job_analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Job analysis not found.",
        )

    resume_analysis = (
        db.query(ResumeAnalysis)
        .filter(ResumeAnalysis.resume_id == resume_id)
        .first()
    )

    if resume_analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Resume analysis not found.",
        )

    result = calculate_match(
        candidate_skills=resume_analysis.skills,
        required_skills=job_analysis.required_skills,
        candidate_years=0,
        required_years=job_analysis.required_experience_years,
        candidate_seniority=None,
        required_seniority=job_analysis.seniority,
        impact_statements=resume_analysis.impact_statements,
    )

    match_result = MatchResult(
        job_id=job_id,
        resume_id=resume_id,
        overall_score=result.overall_score,
        skill_score=result.skill_score,
        experience_score=result.experience_score,
        seniority_score=result.seniority_score,
        impact_score=result.impact_score,
        matched_skills=result.matched_skills,
        missing_skills=result.missing_skills,
    )

    db.add(match_result)
    db.commit()
    db.refresh(match_result)

    return match_result