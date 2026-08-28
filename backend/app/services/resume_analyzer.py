import re


KNOWN_SKILLS = {
    "python",
    "java",
    "javascript",
    "typescript",
    "c++",
    "c#",
    "fastapi",
    "django",
    "flask",
    "react",
    "node.js",
    "postgresql",
    "mysql",
    "mongodb",
    "redis",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "git",
    "linux",
    "sql",
}


SENIORITY_LEVELS = (
    ("principal", "principal"),
    ("staff", "staff"),
    ("lead", "lead"),
    ("senior", "senior"),
    ("mid-level", "mid"),
    ("mid level", "mid"),
    ("junior", "junior"),
    ("entry level", "entry"),
    ("intern", "intern"),
)


def extract_skills(text: str) -> list[str]:
    text_lower = text.lower()

    found = []

    for skill in KNOWN_SKILLS:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"

        if re.search(pattern, text_lower):
            found.append(skill)

    return sorted(found)


def extract_impact_statements(text: str) -> list[str]:
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    impact_keywords = (
        "improved",
        "increased",
        "decreased",
        "reduced",
        "optimized",
        "saved",
        "grew",
        "built",
        "developed",
        "led",
    )

    return [
        line
        for line in lines
        if line.lower().startswith(impact_keywords)
    ]


def extract_seniority(text: str) -> str | None:
    text_lower = text.lower()

    for keyword, level in SENIORITY_LEVELS:
        if keyword in text_lower:
            return level

    return None


def extract_experience_years(text: str) -> float | None:
    """
    Extract an explicit total experience statement.

    Examples:
        "3 years of experience"
        "5+ years experience"
        "2 years of professional experience"
    """

    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+of\s+(?:professional\s+)?experience",
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+experience",
    ]

    for pattern in patterns:
        match = re.search(
            pattern,
            text.lower(),
        )

        if match:
            return float(match.group(1))

    return None


def analyze_resume(text: str) -> dict:
    return {
        "skills": extract_skills(text),
        "impact_statements": extract_impact_statements(text),
        "experience_years": extract_experience_years(text),
        "seniority": extract_seniority(text),
    }