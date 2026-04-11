"""
AI Career Navigator
━━━━━━━━━━━━━━━━━━
Readiness calculator + Next Best Action (NBA) system.
"You are 40% ready for Data Science" + "Your next best action is..."
"""
from typing import Dict, Any, List


DOMAIN_REQUIREMENTS = {
    "Machine Learning": {"core": ["Python", "NumPy", "Pandas", "Scikit-learn", "TensorFlow"], "nice": ["PyTorch", "Statistics", "Linear Algebra", "Docker", "MLflow"]},
    "Data Science": {"core": ["Python", "SQL", "Pandas", "Statistics", "Matplotlib"], "nice": ["Tableau", "Seaborn", "Scikit-learn", "A/B Testing", "Storytelling"]},
    "Full Stack Development": {"core": ["HTML", "CSS", "JavaScript", "React", "Node.js"], "nice": ["TypeScript", "PostgreSQL", "Docker", "Git", "REST API"]},
    "Frontend Development": {"core": ["HTML", "CSS", "JavaScript", "React"], "nice": ["TypeScript", "Tailwind", "Vite", "Figma", "Accessibility"]},
    "Backend Development": {"core": ["Python", "SQL", "REST API", "Git"], "nice": ["Docker", "Redis", "PostgreSQL", "Node.js", "Microservices"]},
    "Cybersecurity": {"core": ["Linux", "Networking", "Python", "OWASP"], "nice": ["Penetration Testing", "Wireshark", "Nmap", "SIEM", "Forensics"]},
    "Cloud Computing": {"core": ["Linux", "AWS", "Docker", "Networking"], "nice": ["Kubernetes", "Terraform", "CI/CD", "Serverless", "Monitoring"]},
    "Mobile Development": {"core": ["Flutter", "Dart", "REST API"], "nice": ["Firebase", "State Management", "UI/UX", "App Publishing", "Testing"]},
}

NBA_ACTIONS = {
    "no_skills": {"action": "Add your skills to your profile", "type": "profile", "impact": "high", "icon": "🎯"},
    "no_resume": {"action": "Upload your resume for AI skill extraction", "type": "resume", "impact": "high", "icon": "📄"},
    "no_domain": {"action": "Set your preferred career domain", "type": "profile", "impact": "high", "icon": "🧭"},
    "low_skills": {"action": "Learn {skill} — it's critical for {domain}", "type": "learning", "impact": "high", "icon": "📚"},
    "no_bio": {"action": "Write a professional bio to improve recommendations", "type": "profile", "impact": "medium", "icon": "✍️"},
    "apply": {"action": "Apply to top-matched internships on your dashboard", "type": "opportunity", "impact": "high", "icon": "💼"},
    "project": {"action": "Build a {domain} project for your portfolio", "type": "growth", "impact": "medium", "icon": "🔨"},
    "interview": {"action": "Practice mock interviews for {domain}", "type": "preparation", "impact": "medium", "icon": "🎤"},
}


def calculate_readiness(profile, db=None) -> Dict[str, Any]:
    """Calculate career readiness and determine next best action."""
    domain = getattr(profile, "preferred_domain", "") or "Full Stack Development"
    user_skills = set()
    for field in [getattr(profile, "skills", ""), getattr(profile, "resume_skills", "")]:
        if field:
            for s in field.split(","):
                user_skills.add(s.strip().lower())

    # Get requirements for target domain
    reqs = DOMAIN_REQUIREMENTS.get(domain, DOMAIN_REQUIREMENTS["Full Stack Development"])
    core = reqs["core"]
    nice = reqs["nice"]

    # Calculate readiness
    core_matched = [s for s in core if s.lower() in user_skills]
    nice_matched = [s for s in nice if s.lower() in user_skills]
    core_missing = [s for s in core if s.lower() not in user_skills]
    nice_missing = [s for s in nice if s.lower() not in user_skills]

    core_pct = len(core_matched) / max(len(core), 1) * 70   # core = 70% weight
    nice_pct = len(nice_matched) / max(len(nice), 1) * 30   # nice = 30% weight
    readiness = int(core_pct + nice_pct)

    has_resume = bool(getattr(profile, "resume_skills", ""))
    has_bio = bool(getattr(profile, "bio", ""))
    has_domain = bool(getattr(profile, "preferred_domain", ""))

    # Determine NBA
    if not user_skills:
        nba = {**NBA_ACTIONS["no_skills"]}
    elif not has_domain:
        nba = {**NBA_ACTIONS["no_domain"]}
    elif not has_resume:
        nba = {**NBA_ACTIONS["no_resume"]}
    elif core_missing:
        nba = {**NBA_ACTIONS["low_skills"]}
        nba["action"] = nba["action"].format(skill=core_missing[0], domain=domain)
    elif not has_bio:
        nba = {**NBA_ACTIONS["no_bio"]}
    elif readiness >= 60:
        nba = {**NBA_ACTIONS["apply"]}
    else:
        nba = {**NBA_ACTIONS["project"]}
        nba["action"] = nba["action"].format(domain=domain)

    # Domain readiness breakdown
    all_domains = []
    for d, r in DOMAIN_REQUIREMENTS.items():
        d_core = sum(1 for s in r["core"] if s.lower() in user_skills)
        d_nice = sum(1 for s in r["nice"] if s.lower() in user_skills)
        d_pct = int(d_core / max(len(r["core"]), 1) * 70 + d_nice / max(len(r["nice"]), 1) * 30)
        all_domains.append({"domain": d, "readiness": d_pct})
    all_domains.sort(key=lambda x: x["readiness"], reverse=True)

    return {
        "target_domain": domain,
        "readiness": readiness,
        "core_skills_matched": core_matched,
        "core_skills_missing": core_missing,
        "nice_skills_matched": nice_matched,
        "nice_skills_missing": nice_missing,
        "next_best_action": nba,
        "all_domains_readiness": all_domains,
    }
