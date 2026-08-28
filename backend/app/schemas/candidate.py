from datetime import datetime

from pydantic import BaseModel, EmailStr


class CandidateCreate(BaseModel):
    name: str
    email: EmailStr | None = None


class CandidateResponse(BaseModel):
    id: int
    name: str
    email: str | None
    created_at: datetime

    model_config = {
        "from_attributes": True
    }