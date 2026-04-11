"""
Digital Career Twin
━━━━━━━━━━━━━━━━━━
Simulates alternative career paths for the user.
Compares outcomes like success probability, time to first job,
salary potential, and skill match across multiple domains.
"""
from typing import Dict, Any, List


CAREER_SIMULATIONS = {
    "Machine Learning": {
        "success_probability": 82,
        "time_to_job": "8-14 months",
        "entry_salary_range": "$70K-$120K",
        "demand_trend": "Rising 📈",
        "difficulty": "Hard",
        "key_skills": ["Python", "TensorFlow", "Statistics", "Math", "Data Wrangling"],
        "market_saturation": "Medium",
        "remote_friendly": True,
    },
    "Data Science": {
        "success_probability": 78,
        "time_to_job": "6-12 months",
        "entry_salary_range": "$65K-$110K",
        "demand_trend": "Rising 📈",
        "difficulty": "Medium-Hard",
        "key_skills": ["Python", "SQL", "Statistics", "Tableau", "Pandas"],
        "market_saturation": "High",
        "remote_friendly": True,
    },
    "Full Stack Development": {
        "success_probability": 85,
        "time_to_job": "4-8 months",
        "entry_salary_range": "$55K-$100K",
        "demand_trend": "Stable ➡️",
        "difficulty": "Medium",
        "key_skills": ["React", "Node.js", "SQL", "Docker", "Git"],
        "market_saturation": "High",
        "remote_friendly": True,
    },
    "Frontend Development": {
        "success_probability": 88,
        "time_to_job": "3-6 months",
        "entry_salary_range": "$50K-$90K",
        "demand_trend": "Stable ➡️",
        "difficulty": "Medium",
        "key_skills": ["React", "TypeScript", "CSS", "JavaScript", "Figma"],
        "market_saturation": "High",
        "remote_friendly": True,
    },
    "Backend Development": {
        "success_probability": 84,
        "time_to_job": "4-8 months",
        "entry_salary_range": "$55K-$105K",
        "demand_trend": "Stable ➡️",
        "difficulty": "Medium",
        "key_skills": ["Python", "Node.js", "PostgreSQL", "Docker", "Redis"],
        "market_saturation": "Medium",
        "remote_friendly": True,
    },
    "Cybersecurity": {
        "success_probability": 76,
        "time_to_job": "8-14 months",
        "entry_salary_range": "$60K-$110K",
        "demand_trend": "Rising Fast 🚀",
        "difficulty": "Hard",
        "key_skills": ["Linux", "Networking", "Python", "OWASP", "Pentesting"],
        "market_saturation": "Low",
        "remote_friendly": True,
    },
    "Cloud Computing": {
        "success_probability": 80,
        "time_to_job": "6-10 months",
        "entry_salary_range": "$65K-$115K",
        "demand_trend": "Rising Fast 🚀",
        "difficulty": "Medium-Hard",
        "key_skills": ["AWS", "Docker", "Kubernetes", "Terraform", "Linux"],
        "market_saturation": "Low",
        "remote_friendly": True,
    },
    "Mobile Development": {
        "success_probability": 79,
        "time_to_job": "5-9 months",
        "entry_salary_range": "$55K-$95K",
        "demand_trend": "Stable ➡️",
        "difficulty": "Medium",
        "key_skills": ["Flutter", "Dart", "Firebase", "REST API", "UI/UX"],
        "market_saturation": "Medium",
        "remote_friendly": True,
    },
}


def _calculate_personal_match(profile, career_skills: List[str]) -> int:
    """Calculate how well user's current skills match a career path."""
    if not profile:
        return 30
    user_skills = set()
    for field in [getattr(profile, "skills", ""), getattr(profile, "resume_skills", "")]:
        if field:
            for s in field.split(","):
                user_skills.add(s.strip().lower())
    if not user_skills:
        return 25
    matched = sum(1 for s in career_skills if s.lower() in user_skills)
    return min(100, int(matched / max(len(career_skills), 1) * 100))


def simulate_career_twin(profile=None) -> Dict[str, Any]:
    """
    Simulate multiple career paths and return comparison data.
    Returns the user's "digital twin" analyzing each path.
    """
    simulations = []

    for domain, data in CAREER_SIMULATIONS.items():
        match = _calculate_personal_match(profile, data["key_skills"])
        # Adjust success probability based on personal match
        adjusted_success = min(99, int(data["success_probability"] * (0.5 + match / 200)))

        simulations.append({
            "domain": domain,
            "success_probability": adjusted_success,
            "personal_match": match,
            "time_to_job": data["time_to_job"],
            "entry_salary_range": data["entry_salary_range"],
            "demand_trend": data["demand_trend"],
            "difficulty": data["difficulty"],
            "key_skills_needed": data["key_skills"],
            "market_saturation": data["market_saturation"],
            "remote_friendly": data["remote_friendly"],
        })

    # Sort by adjusted success probability
    simulations.sort(key=lambda x: x["success_probability"], reverse=True)

    best = simulations[0]
    fastest = min(simulations, key=lambda x: int(x["time_to_job"].split("-")[0]))

    return {
        "simulations": simulations,
        "recommended_path": best["domain"],
        "fastest_path": fastest["domain"],
        "insight": f"Your digital twin predicts **{best['domain']}** as your strongest path "
                   f"({best['success_probability']}% success). For fastest entry, consider "
                   f"**{fastest['domain']}** ({fastest['time_to_job']}).",
    }
