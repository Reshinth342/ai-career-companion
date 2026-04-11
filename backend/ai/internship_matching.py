from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List, Set, Tuple

from ai.skill_analyzer import LEARNING_RESOURCES


_SKILL_ALIAS = {
    "js": "javascript",
    "javascript": "javascript",
    "ts": "typescript",
    "node": "node.js",
    "nodejs": "node.js",
    "node.js": "node.js",
    "reactjs": "react",
    "ml": "machine learning",
    "ai": "machine learning",
    "nlp": "nlp",
    "cv": "computer vision",
    "rest": "rest api",
    "restful api": "rest api",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "k8s": "kubernetes",
    "aws cloud": "aws",
}


def _normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def _clean_skill(text: str) -> str:
    cleaned = _normalize_space(text.replace("_", " ").replace("-", " "))
    if not cleaned:
        return ""
    key = re.sub(r"[^a-z0-9.+ ]", "", cleaned)
    key_compact = key.replace(" ", "")
    if key in _SKILL_ALIAS:
        return _SKILL_ALIAS[key]
    if key_compact in _SKILL_ALIAS:
        return _SKILL_ALIAS[key_compact]
    return key


def split_skill_text(text: str) -> List[str]:
    if not text:
        return []
    parts = re.split(r"[,;\n|]", text)
    out: List[str] = []
    for part in parts:
        item = _clean_skill(part)
        if item:
            out.append(item)
    return out


def extract_profile_skills(profile: Any) -> Set[str]:
    values: Set[str] = set()
    if not profile:
        return values

    for field_name in ("skills", "resume_skills"):
        raw = getattr(profile, field_name, "") or ""
        values.update(split_skill_text(raw))

    return values


def extract_internship_skills(internship: Any) -> Set[str]:
    return set(split_skill_text(getattr(internship, "requirements", "") or ""))


def _skill_token_set(skill: str) -> Set[str]:
    return {t for t in re.split(r"\W+", skill) if len(t) >= 2}


def _is_skill_match(user_skill: str, required_skill: str) -> bool:
    if user_skill == required_skill:
        return True
    if user_skill in required_skill and len(user_skill) >= 3:
        return True
    if required_skill in user_skill and len(required_skill) >= 3:
        return True

    user_tokens = _skill_token_set(user_skill)
    req_tokens = _skill_token_set(required_skill)
    if not user_tokens or not req_tokens:
        return False

    overlap = user_tokens & req_tokens
    return len(overlap) > 0 and (len(overlap) >= min(len(user_tokens), len(req_tokens)) / 2)


def match_skills(user_skills: Iterable[str], required_skills: Iterable[str]) -> Tuple[List[str], List[str]]:
    user = sorted(set(user_skills))
    required = sorted(set(required_skills))

    matched: List[str] = []
    missing: List[str] = []

    for req in required:
        if any(_is_skill_match(u, req) for u in user):
            matched.append(req)
        else:
            missing.append(req)

    return matched, missing


def compute_resume_quality(profile: Any, skill_count: int) -> Tuple[float, Dict[str, float]]:
    if not profile:
        breakdown = {
            "summary": 0.0,
            "skills": 0.0,
            "education": 0.0,
            "resume_file": 0.0,
            "academic": 0.0,
        }
        return 0.0, breakdown

    summary_score = min(1.0, len((profile.bio or "").strip()) / 220.0)
    skills_score = min(1.0, skill_count / 10.0)
    education_score = 0.0
    if (profile.degree or "").strip():
        education_score += 0.5
    if (profile.university or "").strip():
        education_score += 0.5

    resume_file_score = 1.0 if (profile.resume_path or "").strip() or (profile.resume_skills or "").strip() else 0.0

    cgpa = float(profile.cgpa or 0.0)
    academic_score = min(1.0, max(0.0, cgpa / 10.0))

    total = (
        0.30 * summary_score
        + 0.30 * skills_score
        + 0.20 * education_score
        + 0.10 * resume_file_score
        + 0.10 * academic_score
    )

    breakdown = {
        "summary": round(summary_score, 4),
        "skills": round(skills_score, 4),
        "education": round(education_score, 4),
        "resume_file": round(resume_file_score, 4),
        "academic": round(academic_score, 4),
    }
    return min(1.0, round(total, 4)), breakdown


def compute_interest_match(profile: Any, internship: Any) -> float:
    if not profile:
        return 0.0

    interest_terms = set(split_skill_text(getattr(profile, "interests", "") or ""))
    preferred_domain = _clean_skill(getattr(profile, "preferred_domain", "") or "")
    if preferred_domain:
        interest_terms.add(preferred_domain)

    if not interest_terms:
        return 0.0

    job_text = " ".join(
        [
            (getattr(internship, "title", "") or "").lower(),
            (getattr(internship, "domain", "") or "").lower(),
            (getattr(internship, "description", "") or "").lower(),
            (getattr(internship, "requirements", "") or "").lower(),
        ]
    )

    hits = 0
    for term in interest_terms:
        if term and term in job_text:
            hits += 1

    return round(min(1.0, hits / max(1, len(interest_terms))), 4)


def compute_location_match(profile: Any, internship: Any) -> float:
    preferred = _normalize_space(getattr(profile, "preferred_location", "") or "") if profile else ""
    location = _normalize_space(getattr(internship, "location", "") or "")
    is_remote = bool(getattr(internship, "is_remote", False))

    if is_remote:
        if not preferred:
            return 1.0
        if any(token in preferred for token in ("remote", "any", "flexible", "work from home")):
            return 1.0
        return 0.7

    if not preferred:
        return 0.5

    if preferred in location or location in preferred:
        return 1.0

    pref_tokens = [t for t in re.split(r"[^a-z0-9]+", preferred) if len(t) >= 3]
    if any(t in location for t in pref_tokens):
        return 0.7

    return 0.0


def build_resume_status(profile: Any, skill_count: int) -> Dict[str, Any]:
    quality, breakdown = compute_resume_quality(profile, skill_count)
    score = int(round(quality * 100))

    if score >= 80:
        label = "Strong"
        summary = "Your resume foundation is strong for applications."
    elif score >= 60:
        label = "Improving"
        summary = "Your resume is decent, but a few upgrades can improve outcomes."
    elif score >= 40:
        label = "Needs Work"
        summary = "Your resume needs clearer content and stronger skills coverage."
    else:
        label = "Incomplete"
        summary = "Complete your profile and resume content for better matching."

    return {
        "score": score,
        "label": label,
        "summary": summary,
        "factors": breakdown,
    }


def compute_career_score(profile: Any, skill_count: int) -> int:
    quality, _ = compute_resume_quality(profile, skill_count)
    return int(round(quality * 100))


def _skill_gap_suggestions(missing_skills: List[str]) -> List[str]:
    suggestions: List[str] = []
    for skill in missing_skills[:5]:
        resource = LEARNING_RESOURCES.get(skill)
        if resource:
            suggestions.append(f"Learn {skill} on {resource['platform']}")
        else:
            suggestions.append(f"Build a project that uses {skill}")
    return suggestions


def _readiness_from_components(
    skill_match: float,
    resume_quality: float,
    interest_match: float,
    location_match: float,
    required_count: int,
    missing_count: int,
) -> int:
    readiness = (
        0.45 * skill_match
        + 0.40 * resume_quality
        + 0.10 * interest_match
        + 0.05 * location_match
    )

    if required_count > 0:
        missing_ratio = missing_count / required_count
        readiness *= (1.0 - 0.25 * missing_ratio)

    return int(round(max(0.0, min(1.0, readiness)) * 100))


def score_single_internship(profile: Any, internship: Any, user_skills: Set[str] | None = None) -> Dict[str, Any]:
    user_skills = user_skills if user_skills is not None else extract_profile_skills(profile)
    required_skills = extract_internship_skills(internship)

    matched_skills, missing_skills = match_skills(user_skills, required_skills)
    skill_match = round(len(matched_skills) / max(1, len(required_skills)), 4) if required_skills else 0.0

    resume_quality, resume_breakdown = compute_resume_quality(profile, len(user_skills))
    interest_match = compute_interest_match(profile, internship)
    location_match = compute_location_match(profile, internship)

    final_score = (
        0.5 * skill_match
        + 0.2 * resume_quality
        + 0.2 * interest_match
        + 0.1 * location_match
    )

    match_score = int(round(max(0.0, min(1.0, final_score)) * 100))
    apply_readiness = _readiness_from_components(
        skill_match,
        resume_quality,
        interest_match,
        location_match,
        len(required_skills),
        len(missing_skills),
    )

    why = []
    if required_skills:
        why.append(f"You match {len(matched_skills)}/{len(required_skills)} required skills.")
    else:
        why.append("This internship does not list explicit required skills.")

    why.append(f"Your resume quality score is {int(round(resume_quality * 100))}%.")

    if interest_match > 0:
        why.append(f"Your interests align with this role at {int(round(interest_match * 100))}%.")
    else:
        why.append("Add interests in your profile to improve recommendation quality.")

    if location_match >= 0.7:
        why.append("The location setup aligns well with your preference.")
    elif location_match > 0:
        why.append("The location partially aligns with your preference.")
    else:
        why.append("Location alignment is currently low for this role.")

    return {
        "internship": internship,
        "match_score": match_score,
        "apply_readiness": apply_readiness,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "why_this_internship": why,
        "skill_gap_suggestions": _skill_gap_suggestions(missing_skills),
        "component_scores": {
            "skill_match": int(round(skill_match * 100)),
            "resume_quality": int(round(resume_quality * 100)),
            "interest_match": int(round(interest_match * 100)),
            "location_match": int(round(location_match * 100)),
        },
        "resume_status": {
            "score": int(round(resume_quality * 100)),
            "factors": resume_breakdown,
        },
    }


def rank_internships_for_profile(profile: Any, internships: Iterable[Any], limit: int = 50) -> List[Dict[str, Any]]:
    user_skills = extract_profile_skills(profile)
    scored = [score_single_internship(profile, internship, user_skills=user_skills) for internship in internships]

    scored.sort(
        key=lambda item: (
            item["match_score"],
            item["component_scores"]["skill_match"],
            getattr(item["internship"], "stipend", 0) or 0,
        ),
        reverse=True,
    )

    if limit and limit > 0:
        return scored[:limit]
    return scored
