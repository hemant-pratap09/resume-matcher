import re

from app.services.resume_analyzer import KNOWN_SKILLS


def extract_job_skills(description: str) -> list[str]:
    text = description.lower()

    found = []

    for skill in KNOWN_SKILLS:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"

        if re.search(pattern, text):
            found.append(skill)

    return sorted(found)


def extract_experience_years(description: str) -> int | None:
    patterns = [
        r"(\d+)\+?\s*years?\s+of\s+experience",
        r"(\d+)\+?\s*years?\s+experience",
    ]

    for pattern in patterns:
        match = re.search(
            pattern,
            description.lower(),
        )

        if match:
            return int(match.group(1))

    return None


def extract_seniority(description: str) -> str | None:
    text = description.lower()

    levels = [
        ("intern", "intern"),
        ("entry level", "entry"),
        ("junior", "junior"),
        ("mid level", "mid"),
        ("mid-level", "mid"),
        ("senior", "senior"),
        ("lead", "lead"),
        ("principal", "principal"),
        ("staff", "staff"),
    ]

    for keyword, level in levels:
        if keyword in text:
            return level

    return None


def analyze_job(description: str) -> dict:
    return {
        "required_skills": extract_job_skills(description),
        "preferred_skills": [],
        "required_experience_years": extract_experience_years(
            description
        ),
        "seniority": extract_seniority(description),
    }