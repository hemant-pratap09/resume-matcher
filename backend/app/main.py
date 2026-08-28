from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.resumes import router as resumes_router
from app.api.candidates import router as candidates_router
from app.api.matches import router as matches_router
from app.api.jobs import router as jobs_router

app = FastAPI(
    title="Smart Resume-to-Role Matching Engine",
    description="AI-powered semantic hiring platform",
    version="0.1.0"
)

app.include_router(matches_router)
app.include_router(jobs_router)
app.include_router(health_router)
app.include_router(resumes_router)
app.include_router(candidates_router)


@app.get("/")
def root():
    return {
        "project": "Resume Matcher",
        "status": "running"
    }