from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.resume import Resume

from app.models.resume_analysis import ResumeAnalysis
from app.services.resume_analyzer import analyze_resume

from app.services.resume_parser import (
    SUPPORTED_EXTENSIONS,
    ResumeParserError,
    extract_text,
)


router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"],
)


STORAGE_DIRECTORY = Path("storage/resumes")
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.post(
    "/upload",
    status_code=status.HTTP_201_CREATED,
)
async def upload_resume(
    candidate_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF and DOCX files are supported.",
        )

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Resume file must be smaller than 10 MB.",
        )

    STORAGE_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    stored_filename = f"{uuid4()}{extension}"
    file_path = STORAGE_DIRECTORY / stored_filename

    file_path.write_bytes(content)

    try:
        raw_text = extract_text(str(file_path))
    except ResumeParserError as exc:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

    resume = Resume(
        candidate_id=candidate_id,
        filename=file.filename or stored_filename,
        file_path=str(file_path),
        raw_text=raw_text,
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    analysis = analyze_resume(raw_text)

    resume_analysis = ResumeAnalysis(
        resume_id=resume.id,
        skills=analysis["skills"],
        impact_statements=analysis["impact_statements"],
        experience_years=analysis["experience_years"],
        seniority=analysis["seniority"],
        analysis_version="0.1.0",
    )
    db.add(resume_analysis)
    db.commit()

    return {
        "id": resume.id,
        "candidate_id": resume.candidate_id,
        "filename": resume.filename,
        "text_length": len(raw_text),
        "status": "processed",
    }