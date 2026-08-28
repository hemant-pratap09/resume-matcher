from app.services.job_analyzer import analyze_job


job_description = """
We are hiring a Senior Backend Engineer.

The candidate should have 3+ years of experience
building production backend systems.

Required skills:
Python
FastAPI
PostgreSQL
Docker
AWS

Experience with Git and Linux is preferred.
"""


result = analyze_job(job_description)

print(result)