from app.services.resume_analyzer import analyze_resume


resume_text = """
John Doe
Senior Software Engineer

Professional Experience: 3 years

Experience
Senior Software Engineer — ABC Technologies
2023–2026

Developed Python and FastAPI backend services.
Built REST APIs and PostgreSQL databases.
Improved API response time by 35%.

Skills
Python
FastAPI
PostgreSQL
Docker
AWS
Git
"""


result = analyze_resume(resume_text)

print(result)