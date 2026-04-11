"""
Predictive Intelligence Engine
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Predicts skill demand trends and career success probability.
"""
from typing import Dict, Any, List
import random


SKILL_TRENDS = {
    "Python": {"current_demand": 95, "trend": "stable", "growth_6m": 3, "category": "Programming"},
    "JavaScript": {"current_demand": 92, "trend": "stable", "growth_6m": 2, "category": "Programming"},
    "TypeScript": {"current_demand": 85, "trend": "rising", "growth_6m": 12, "category": "Programming"},
    "Rust": {"current_demand": 55, "trend": "rising_fast", "growth_6m": 25, "category": "Programming"},
    "Go": {"current_demand": 65, "trend": "rising", "growth_6m": 10, "category": "Programming"},
    "React": {"current_demand": 88, "trend": "stable", "growth_6m": 3, "category": "Frontend"},
    "Next.js": {"current_demand": 72, "trend": "rising", "growth_6m": 15, "category": "Frontend"},
    "TensorFlow": {"current_demand": 75, "trend": "stable", "growth_6m": 2, "category": "AI/ML"},
    "PyTorch": {"current_demand": 78, "trend": "rising", "growth_6m": 14, "category": "AI/ML"},
    "LLM/GenAI": {"current_demand": 70, "trend": "rising_fast", "growth_6m": 40, "category": "AI/ML"},
    "Prompt Engineering": {"current_demand": 60, "trend": "rising_fast", "growth_6m": 35, "category": "AI/ML"},
    "Docker": {"current_demand": 82, "trend": "stable", "growth_6m": 5, "category": "DevOps"},
    "Kubernetes": {"current_demand": 75, "trend": "rising", "growth_6m": 10, "category": "DevOps"},
    "AWS": {"current_demand": 85, "trend": "stable", "growth_6m": 4, "category": "Cloud"},
    "Terraform": {"current_demand": 68, "trend": "rising", "growth_6m": 12, "category": "DevOps"},
    "SQL": {"current_demand": 90, "trend": "stable", "growth_6m": 1, "category": "Data"},
    "PostgreSQL": {"current_demand": 78, "trend": "rising", "growth_6m": 8, "category": "Data"},
    "MongoDB": {"current_demand": 65, "trend": "stable", "growth_6m": 2, "category": "Data"},
    "Cybersecurity": {"current_demand": 80, "trend": "rising_fast", "growth_6m": 18, "category": "Security"},
    "Flutter": {"current_demand": 62, "trend": "rising", "growth_6m": 9, "category": "Mobile"},
    "Node.js": {"current_demand": 80, "trend": "stable", "growth_6m": 3, "category": "Backend"},
    "GraphQL": {"current_demand": 55, "trend": "rising", "growth_6m": 8, "category": "Backend"},
    "Redis": {"current_demand": 60, "trend": "stable", "growth_6m": 3, "category": "Backend"},
    "Git": {"current_demand": 95, "trend": "stable", "growth_6m": 1, "category": "Tools"},
}

TREND_LABELS = {
    "rising_fast": "🚀 Rising Fast",
    "rising": "📈 Rising",
    "stable": "➡️ Stable",
    "declining": "📉 Declining",
}


def get_skill_trends(user_skills: list = None) -> Dict[str, Any]:
    """Get skill demand trends, optionally highlighting user's skills."""
    user_set = set(s.lower() for s in (user_skills or []))
    trends = []
    for skill, data in SKILL_TRENDS.items():
        trends.append({
            "skill": skill,
            "demand": data["current_demand"],
            "trend": TREND_LABELS.get(data["trend"], data["trend"]),
            "growth_6m": data["growth_6m"],
            "category": data["category"],
            "user_has": skill.lower() in user_set,
        })

    # Sort: rising fast first, then by demand
    priority = {"rising_fast": 0, "rising": 1, "stable": 2, "declining": 3}
    trends.sort(key=lambda x: (
        priority.get(list(SKILL_TRENDS.values())[trends.index(x)].get("trend", "stable") if trends.index(x) < len(SKILL_TRENDS) else "stable", 2),
        -x["demand"],
    ))

    # Rising stars
    rising = [t for t in trends if "Rising" in t["trend"]][:5]

    return {
        "all_trends": trends,
        "rising_stars": rising,
        "total_tracked": len(trends),
    }


def predict_career_success(profile) -> Dict[str, Any]:
    """Predict career success probability based on profile completeness and skills."""
    factors = {}
    total = 0

    # Skills breadth (0-25)
    skills = (getattr(profile, "skills", "") or "").split(",")
    skill_count = len([s for s in skills if s.strip()])
    skill_score = min(25, skill_count * 4)
    factors["skills_breadth"] = {"score": skill_score, "max": 25, "detail": f"{skill_count} skills listed"}
    total += skill_score

    # Resume quality (0-20)
    has_resume = bool(getattr(profile, "resume_skills", ""))
    resume_score = 20 if has_resume else 0
    factors["resume_quality"] = {"score": resume_score, "max": 20, "detail": "Resume uploaded" if has_resume else "No resume"}
    total += resume_score

    # Domain focus (0-15)
    has_domain = bool(getattr(profile, "preferred_domain", ""))
    domain_score = 15 if has_domain else 0
    factors["domain_focus"] = {"score": domain_score, "max": 15, "detail": getattr(profile, "preferred_domain", "None") or "None"}
    total += domain_score

    # Education (0-15)
    has_edu = bool(getattr(profile, "university", "") and getattr(profile, "degree", ""))
    edu_score = 15 if has_edu else (8 if getattr(profile, "university", "") else 0)
    factors["education"] = {"score": edu_score, "max": 15, "detail": getattr(profile, "degree", "Not specified") or "Not specified"}
    total += edu_score

    # Profile completeness (0-15)
    has_bio = bool(getattr(profile, "bio", ""))
    has_name = bool(getattr(profile, "full_name", ""))
    complete_score = (5 if has_name else 0) + (5 if has_bio else 0) + (5 if has_domain else 0)
    factors["profile_completeness"] = {"score": complete_score, "max": 15, "detail": f"{int(complete_score/15*100)}% complete"}
    total += complete_score

    # Interest alignment (0-10)
    has_interests = bool(getattr(profile, "interests", ""))
    interest_score = 10 if has_interests else 0
    factors["interest_alignment"] = {"score": interest_score, "max": 10, "detail": "Interests specified" if has_interests else "No interests"}
    total += interest_score

    # Grade
    if total >= 85:
        grade, msg = "A+", "Outstanding! You're well-prepared for career success."
    elif total >= 70:
        grade, msg = "A", "Excellent positioning. Focus on building projects now."
    elif total >= 55:
        grade, msg = "B", "Good foundation. Fill skill gaps and build a portfolio."
    elif total >= 40:
        grade, msg = "C", "Making progress. Focus on adding skills and uploading your resume."
    else:
        grade, msg = "D", "Just getting started. Complete your profile and add skills!"

    return {
        "success_score": total,
        "grade": grade,
        "prediction": msg,
        "factors": factors,
    }
