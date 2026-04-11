"""
Career Timeline Generator
━━━━━━━━━━━━━━━━━━━━━━━━━
Projects where the user will be in 3, 6, and 12 months
based on current skills, readiness, and trajectory.
"""
from typing import Dict, Any


def generate_timeline(profile=None) -> Dict[str, Any]:
    """Generate a 3/6/12 month career projection."""
    domain = getattr(profile, "preferred_domain", "Software Development") or "Software Development"
    skills = (getattr(profile, "skills", "") or "").split(",")
    skill_count = len([s for s in skills if s.strip()])
    has_resume = bool(getattr(profile, "resume_skills", ""))

    # Base readiness
    readiness = min(100, skill_count * 10 + (15 if has_resume else 0))

    milestones_3m = {
        "title": "3 Months — Foundation Builder",
        "readiness_projected": min(100, readiness + 25),
        "achievements": [],
        "focus_area": "",
    }
    milestones_6m = {
        "title": "6 Months — Project Builder",
        "readiness_projected": min(100, readiness + 50),
        "achievements": [],
        "focus_area": "",
    }
    milestones_12m = {
        "title": "12 Months — Career Ready",
        "readiness_projected": min(100, readiness + 75),
        "achievements": [],
        "focus_area": "",
    }

    if readiness < 30:
        milestones_3m["achievements"] = [
            f"Complete {domain} fundamentals course",
            "Build your first project",
            "Upload ATS-optimized resume",
            "Set up GitHub portfolio",
        ]
        milestones_3m["focus_area"] = "Learning fundamentals"

        milestones_6m["achievements"] = [
            "Master 3-4 core skills",
            f"Build 2 {domain} projects",
            "Start applying to internships",
            "Complete mock interviews",
        ]
        milestones_6m["focus_area"] = "Building portfolio"

        milestones_12m["achievements"] = [
            f"Land first {domain} internship or freelance role",
            "Contribute to open source",
            "Build professional network",
            "Achieve 70%+ career readiness",
        ]
        milestones_12m["focus_area"] = "Landing opportunities"

    elif readiness < 60:
        milestones_3m["achievements"] = [
            "Fill remaining skill gaps",
            f"Build an impressive {domain} project",
            "Improve ATS score to 80+",
            "Start applying to internships",
        ]
        milestones_3m["focus_area"] = "Strengthening skills"

        milestones_6m["achievements"] = [
            "Secure an internship",
            "Build 2 more portfolio projects",
            "Get professional certifications",
            "Grow GitHub contributions",
        ]
        milestones_6m["focus_area"] = "Securing opportunities"

        milestones_12m["achievements"] = [
            "Complete internship successfully",
            f"Transition to junior {domain} role",
            "Mentor others in the community",
            "Achieve 85%+ career readiness",
        ]
        milestones_12m["focus_area"] = "Career transition"

    else:
        milestones_3m["achievements"] = [
            "Apply to top-tier internships",
            "Build an advanced portfolio project",
            "Network at industry events",
            "Practice system design interviews",
        ]
        milestones_3m["focus_area"] = "Applying strategically"

        milestones_6m["achievements"] = [
            "Secure competitive internship",
            "Start building specialization",
            "Publish technical blog posts",
            "Contribute to major open source",
        ]
        milestones_6m["focus_area"] = "Growing expertise"

        milestones_12m["achievements"] = [
            f"Land full-time {domain} role",
            "Build industry reputation",
            "Mentor juniors",
            "Achieve expert-level skills",
        ]
        milestones_12m["focus_area"] = "Becoming an expert"

    return {
        "domain": domain,
        "current_readiness": readiness,
        "milestones": [milestones_3m, milestones_6m, milestones_12m],
        "career_velocity": "Fast 🚀" if readiness >= 60 else ("Moderate 🏃" if readiness >= 30 else "Building 🌱"),
    }
