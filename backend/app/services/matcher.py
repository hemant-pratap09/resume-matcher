from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MatchResult:
    overall_score: float
    skill_score: float
    experience_score: float
    seniority_score: float
    impact_score: float
    matched_skills: list[str]
    missing_skills: list[str]


SENIORITY_LEVELS = {
    "intern": 0,
    "entry": 1,
    "junior": 2,
    "mid": 3,
    "senior": 4,
    "lead": 5,
    "staff": 6,
    "principal": 7,
}


def calculate_skill_score(
    candidate_skills: list[str],
    required_skills: list[str],
) -> tuple[float, list[str], list[str]]:
    candidate = {
        skill.lower()
        for skill in candidate_skills
    }

    required = {
        skill.lower()
        for skill in required_skills
    }

    if not required:
        return 100.0, [], []

    matched = sorted(candidate & required)
    missing = sorted(required - candidate)

    score = (len(matched) / len(required)) * 100

    return score, matched, missing


def calculate_experience_score(
    candidate_years: float | None,
    required_years: float | None,
) -> float:
    if required_years is None:
        return 100.0

    if candidate_years is None:
        return 0.0

    if candidate_years >= required_years:
        return 100.0

    return (candidate_years / required_years) * 100


def calculate_seniority_score(
    candidate_level: str | None,
    required_level: str | None,
) -> float:
    if required_level is None:
        return 100.0

    if candidate_level is None:
        return 0.0

    candidate_value = SENIORITY_LEVELS.get(
        candidate_level.lower()
    )

    required_value = SENIORITY_LEVELS.get(
        required_level.lower()
    )

    if candidate_value is None or required_value is None:
        return 0.0

    if candidate_value >= required_value:
        return 100.0

    difference = required_value - candidate_value

    return max(
        0.0,
        100.0 - (difference * 25.0),
    )


def calculate_impact_score(
    impact_statements: list[str],
) -> float:
    if not impact_statements:
        return 0.0

    quantitative_patterns = (
        "%",
        "million",
        "billion",
        "x ",
        "x faster",
        "requests",
        "users",
        "revenue",
    )

    quantitative_count = sum(
        any(
            pattern in statement.lower()
            for pattern in quantitative_patterns
        )
        for statement in impact_statements
    )

    if quantitative_count:
        return min(
            100.0,
            60.0 + quantitative_count * 20.0,
        )

    return 60.0


def calculate_match(
    candidate_skills: list[str],
    required_skills: list[str],
    candidate_years: float | None,
    required_years: float | None,
    candidate_seniority: str | None,
    required_seniority: str | None,
    impact_statements: list[str],
) -> MatchResult:

    (
        skill_score,
        matched_skills,
        missing_skills,
    ) = calculate_skill_score(
        candidate_skills,
        required_skills,
    )

    experience_score = calculate_experience_score(
        candidate_years,
        required_years,
    )

    seniority_score = calculate_seniority_score(
        candidate_seniority,
        required_seniority,
    )

    impact_score = calculate_impact_score(
        impact_statements,
    )

    overall_score = (
        skill_score * 0.50
        + experience_score * 0.25
        + seniority_score * 0.15
        + impact_score * 0.10
    )

    return MatchResult(
        overall_score=round(overall_score, 2),
        skill_score=round(skill_score, 2),
        experience_score=round(experience_score, 2),
        seniority_score=round(seniority_score, 2),
        impact_score=round(impact_score, 2),
        matched_skills=matched_skills,
        missing_skills=missing_skills,
    )