from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
def health():
    return {
        "status": "healthy",
        "service": "resume-matcher",
        "version": "0.1.0"
    }