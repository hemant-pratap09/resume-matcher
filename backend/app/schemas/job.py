from datetime import datetime

from pydantic import BaseModel


class JobCreate(BaseModel):
    title: str
    description: str


class JobResponse(BaseModel):
    id: int
    title: str
    description: str
    seniority: str | None
    required_experience_years: int | None
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }