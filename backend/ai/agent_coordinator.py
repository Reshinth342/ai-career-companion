"""
Multi-Agent Coordinator
━━━━━━━━━━━━━━━━━━━━━━━
Orchestrates 5 specialized AI agents:
  Resume Agent, Mentor Agent, Skill Agent, Opportunity Agent, Growth Agent
Agents collaborate via the coordinator to provide unified responses.
"""
from typing import Dict, Any, List


def _resume_agent(profile, db=None) -> Dict[str, Any]:
    """Resume Agent — builds & upgrades resumes."""
    from ai.resume_builder import compute_ats_score, enhance_resume
    score_data = compute_ats_score(
        full_name=getattr(profile, "full_name", "") or "",
        email="",
        university=getattr(profile, "university", "") or "",
        degree=getattr(profile, "degree", "") or "",
        cgpa=getattr(profile, "cgpa", 0) or 0,
        skills=getattr(profile, "skills", "") or "",
        bio=getattr(profile, "bio", "") or "",
        resume_skills=getattr(profile, "resume_skills", "") or "",
    )
    enhancement = enhance_resume(
        full_name=getattr(profile, "full_name", "") or "",
        bio=getattr(profile, "bio", "") or "",
        skills=getattr(profile, "skills", "") or "",
        preferred_domain=getattr(profile, "preferred_domain", "") or "",
    )
    return {
        "agent": "Resume Agent",
        "ats_score": score_data["score"],
        "ats_grade": score_data["grade"],
        "top_suggestion": score_data["suggestions"][0] if score_data["suggestions"] else "Resume looks good!",
        "enhanced_summary": enhancement["enhanced_summary"][:200],
    }


def _mentor_agent(profile, db=None) -> Dict[str, Any]:
    """Mentor Agent — gives career advice."""
    domain = getattr(profile, "preferred_domain", "technology") or "technology"
    skills = (getattr(profile, "skills", "") or "").split(",")
    skill_count = len([s for s in skills if s.strip()])

    if skill_count >= 5:
        advice = f"You have a solid foundation with {skill_count} skills. Focus on deepening expertise in {domain} through advanced projects."
    elif skill_count >= 2:
        advice = f"Good start with {skill_count} skills! Add 3-4 more {domain}-specific skills to become competitive."
    else:
        advice = f"Start building your skill set for {domain}. Begin with fundamentals and work through our roadmap."

    return {
        "agent": "Mentor Agent",
        "advice": advice,
        "career_direction": domain,
        "confidence": min(95, skill_count * 15 + 20),
    }


def _skill_agent(profile, db=None) -> Dict[str, Any]:
    """Skill Agent — tracks & improves skills."""
    from ai.skill_analyzer import analyze_skill_gaps
    gap_data = analyze_skill_gaps(profile, db)
    return {
        "agent": "Skill Agent",
        "readiness": gap_data.get("overall_readiness", 0),
        "gap_count": len(gap_data.get("gap_skills", [])),
        "top_gaps": [g["skill"] for g in gap_data.get("gap_skills", [])[:3]],
        "strongest_domain": gap_data.get("domain_readiness", [{}])[0].get("domain", "General") if gap_data.get("domain_readiness") else "General",
    }


def _opportunity_agent(profile, db=None) -> Dict[str, Any]:
    """Opportunity Agent — finds internships/jobs."""
    from ai.recommender import get_recommendations
    try:
        recs = get_recommendations(profile, db, limit=3)
        return {
            "agent": "Opportunity Agent",
            "match_count": len(recs),
            "top_matches": [{"title": r.get("title", ""), "score": r.get("match_score", 0)} for r in recs[:3]],
        }
    except Exception:
        return {"agent": "Opportunity Agent", "match_count": 0, "top_matches": []}


def _growth_agent(profile, db=None) -> Dict[str, Any]:
    """Growth Agent — tracks progress & habits."""
    skills = (getattr(profile, "skills", "") or "").split(",")
    skill_count = len([s for s in skills if s.strip()])
    has_resume = bool(getattr(profile, "resume_skills", ""))
    has_bio = bool(getattr(profile, "bio", ""))

    completeness = 0
    completeness += 20 if getattr(profile, "full_name", "") else 0
    completeness += 15 if getattr(profile, "university", "") else 0
    completeness += 20 if skill_count >= 3 else (10 if skill_count >= 1 else 0)
    completeness += 15 if has_resume else 0
    completeness += 15 if has_bio else 0
    completeness += 15 if getattr(profile, "preferred_domain", "") else 0

    tips = []
    if not has_resume:
        tips.append("Upload your resume to unlock AI skill extraction")
    if skill_count < 3:
        tips.append("Add more skills to improve internship matching")
    if not has_bio:
        tips.append("Write a professional bio for better recommendations")
    if not tips:
        tips.append("Great profile! Keep applying to internships")

    return {
        "agent": "Growth Agent",
        "profile_completeness": min(100, completeness),
        "growth_tips": tips,
        "xp_estimate": skill_count * 50 + (100 if has_resume else 0),
    }


def run_all_agents(profile, db=None) -> Dict[str, Any]:
    """
    Run all 5 agents and return a unified intelligence report.
    """
    results = {}
    agents = [
        ("resume", _resume_agent),
        ("mentor", _mentor_agent),
        ("skill", _skill_agent),
        ("opportunity", _opportunity_agent),
        ("growth", _growth_agent),
    ]

    for name, agent_fn in agents:
        try:
            results[name] = agent_fn(profile, db)
        except Exception as e:
            results[name] = {"agent": name.title() + " Agent", "error": str(e)}

    # Collaborative insight — combine agent outputs
    skill_readiness = results.get("skill", {}).get("readiness", 0)
    ats_score = results.get("resume", {}).get("ats_score", 0)
    profile_complete = results.get("growth", {}).get("profile_completeness", 0)
    overall_readiness = int((skill_readiness + ats_score + profile_complete) / 3)

    results["collaborative_insight"] = {
        "overall_career_readiness": overall_readiness,
        "summary": f"Your overall career readiness is {overall_readiness}%. "
                   f"Resume: {ats_score}%, Skills: {skill_readiness}%, Profile: {profile_complete}%.",
    }

    return results
