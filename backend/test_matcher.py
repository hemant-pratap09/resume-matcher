from app.services.matcher import calculate_match


candidate_skills = [
    "python",
    "fastapi",
    "postgresql",
    "docker",
    "aws",
    "git",
]

required_skills = [
    "python",
    "fastapi",
    "postgresql",
    "docker",
    "aws",
    "git",
    "linux",
]

impact_statements = [
    "Developed Python and FastAPI backend services.",
    "Built REST APIs and PostgreSQL databases.",
    "Improved API response time by 35%.",
]


result = calculate_match(
    candidate_skills=candidate_skills,
    required_skills=required_skills,
    candidate_years=3,
    required_years=3,
    candidate_seniority="senior",
    required_seniority="senior",
    impact_statements=impact_statements,
)

print(result)