from datetime import datetime

from pydantic import BaseModel


class MatchResponse(BaseModel):
    id: int
    job_id: int
    resume_id: int

    overall_score: float
    skill_score: float
    experience_score: float
    seniority_score: float
    impact_score: float

    matched_skills: list[str]
    missing_skills: list[str]

    created_at: datetime

    model_config = {
        "from_attributes": True
    }