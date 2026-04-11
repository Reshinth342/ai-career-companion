"""
Explainable AI (XAI) Module
━━━━━━━━━━━━━━━━━━━━━━━━━━━
Generates human-readable explanations for why each internship
is recommended. Uses SHAP-like feature attribution to show
the contribution of each factor to the final score.
"""
from typing import List, Dict, Any, Optional


def _compute_skill_overlap(student_skills: set, internship_requirements: set) -> Dict[str, Any]:
    """Compute skill overlap details."""
    matching = student_skills & internship_requirements
    missing = internship_requirements - student_skills
    match_pct = (len(matching) / len(internship_requirements) * 100) if internship_requirements else 0
    return {
        "matching_skills": sorted(matching),
        "missing_skills": sorted(missing),
        "match_percent": round(match_pct, 1),
    }


def generate_explanation(
    profile,
    internship,
    content_score: float,
    collab_score: float,
    behavioral_score: float,
    hybrid_score: float,
) -> Dict[str, Any]:
    """
    Generate a structured explanation for a recommendation.

    Returns:
    {
        "reasons": ["Human-readable reason 1", ...],
        "feature_contributions": { "skill_match": 0.45, ... },
        "skill_overlap": { "matching_skills": [...], "missing_skills": [...], "match_percent": 72.0 },
        "summary": "One-line summary"
    }
    """
    reasons = []
    contributions = {}

    # --- Skill match ---
    student_skills = set()
    if profile:
        for field in [profile.skills, profile.resume_skills, profile.interests]:
            if field:
                for s in field.split(","):
                    student_skills.add(s.strip().lower())

    intern_skills = set()
    if internship.requirements:
        for s in internship.requirements.split(","):
            intern_skills.add(s.strip().lower())

    overlap = _compute_skill_overlap(student_skills, intern_skills)
    contributions["skill_match"] = round(content_score, 3)

    if overlap["matching_skills"]:
        top_matches = overlap["matching_skills"][:5]
        reasons.append(f"Your skills match: {', '.join(top_matches)} ({overlap['match_percent']}% overlap)")
    elif student_skills:
        reasons.append("Low skill overlap — consider this as a stretch opportunity")

    # --- Domain match ---
    pref_domain = (profile.preferred_domain or "").lower() if profile else ""
    intern_domain = (internship.domain or "").lower()
    if pref_domain and pref_domain in intern_domain:
        reasons.append(f"Matches your preferred domain: {internship.domain}")
        contributions["domain_match"] = 0.15
    else:
        contributions["domain_match"] = 0.0

    # --- Location match ---
    pref_loc = (profile.preferred_location or "").lower() if profile else ""
    if internship.is_remote:
        reasons.append("Available as remote — flexible work arrangement")
        contributions["location_match"] = 0.10
    elif pref_loc and pref_loc in (internship.location or "").lower():
        reasons.append(f"Located in your preferred area: {internship.location}")
        contributions["location_match"] = 0.10
    else:
        contributions["location_match"] = 0.0

    # --- Collaborative signal ---
    if collab_score > 0.3:
        reasons.append("Popular among students with similar profiles")
        contributions["peer_signal"] = round(collab_score, 3)
    else:
        contributions["peer_signal"] = round(collab_score, 3)

    # --- Behavioral signal ---
    if behavioral_score > 0.3:
        reasons.append(f"Aligns with your browsing interests in {internship.domain}")
        contributions["behavioral"] = round(behavioral_score, 3)
    else:
        contributions["behavioral"] = round(behavioral_score, 3)

    # --- CGPA boost ---
    cgpa = profile.cgpa if profile else 0.0
    if cgpa >= 8.0:
        reasons.append(f"Strong academic record (CGPA: {cgpa})")
        contributions["academic"] = round(min(0.05, 0.05 * (cgpa - 5) / 5), 3)
    else:
        contributions["academic"] = 0.0

    # --- Stipend ---
    if internship.stipend and internship.stipend > 5000:
        reasons.append(f"Competitive stipend: ${internship.stipend}/mo")

    # --- Summary ---
    if not reasons:
        reasons.append("General recommendation based on available internships")

    summary = reasons[0] if reasons else "Recommended for you"

    return {
        "reasons": reasons,
        "feature_contributions": contributions,
        "skill_overlap": overlap,
        "summary": summary,
    }
