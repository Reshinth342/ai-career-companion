"""
Career Path Predictor + Internship Success Probability
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Predicts likely career paths based on student's skill profile
and calculates internship success probability using multi-factor scoring.
"""
from typing import List, Dict, Any
from collections import Counter
import numpy as np


# Career path definitions: what skills map to what career
CAREER_PATHS = {
    "Data Scientist": {
        "core_skills": {"python", "machine learning", "pandas", "numpy", "sql", "data analysis"},
        "bonus_skills": {"tensorflow", "pytorch", "deep learning", "scikit-learn", "r", "matplotlib", "seaborn"},
        "icon": "📊",
        "description": "Analyze complex datasets and build predictive models",
    },
    "ML Engineer": {
        "core_skills": {"python", "machine learning", "tensorflow", "pytorch", "deep learning"},
        "bonus_skills": {"docker", "kubernetes", "aws", "mlops", "numpy", "scikit-learn"},
        "icon": "🤖",
        "description": "Deploy and scale machine learning systems in production",
    },
    "Full Stack Developer": {
        "core_skills": {"javascript", "html", "css", "react", "node.js", "sql"},
        "bonus_skills": {"typescript", "mongodb", "docker", "rest api", "git", "redux"},
        "icon": "💻",
        "description": "Build end-to-end web applications from frontend to backend",
    },
    "Frontend Developer": {
        "core_skills": {"javascript", "html", "css", "react"},
        "bonus_skills": {"typescript", "vue", "angular", "tailwind", "sass", "redux", "ui/ux"},
        "icon": "🎨",
        "description": "Create beautiful, responsive user interfaces",
    },
    "Backend Developer": {
        "core_skills": {"python", "sql", "rest api", "docker"},
        "bonus_skills": {"java", "node.js", "postgresql", "mongodb", "redis", "kafka", "kubernetes"},
        "icon": "⚙️",
        "description": "Design scalable server-side architectures and APIs",
    },
    "Cloud / DevOps Engineer": {
        "core_skills": {"aws", "docker", "kubernetes", "linux", "ci/cd"},
        "bonus_skills": {"terraform", "ansible", "jenkins", "bash", "git", "gcp", "azure"},
        "icon": "☁️",
        "description": "Manage cloud infrastructure and deployment pipelines",
    },
    "Mobile App Developer": {
        "core_skills": {"flutter", "dart", "android", "ios"},
        "bonus_skills": {"react native", "firebase", "rest api", "kotlin", "swift"},
        "icon": "📱",
        "description": "Build cross-platform mobile applications",
    },
    "NLP / AI Researcher": {
        "core_skills": {"python", "nlp", "pytorch", "transformers", "machine learning"},
        "bonus_skills": {"bert", "deep learning", "tensorflow", "llm", "natural language processing"},
        "icon": "🧠",
        "description": "Research and develop language understanding systems",
    },
    "Cybersecurity Analyst": {
        "core_skills": {"cybersecurity", "linux", "python", "network security"},
        "bonus_skills": {"penetration testing", "bash", "docker", "aws"},
        "icon": "🔒",
        "description": "Protect systems from threats and vulnerabilities",
    },
    "Data Engineer": {
        "core_skills": {"python", "sql", "apache spark", "aws"},
        "bonus_skills": {"hadoop", "kafka", "airflow", "docker", "postgresql", "mongodb", "dbt"},
        "icon": "🔧",
        "description": "Build and maintain data pipelines at scale",
    },
    "Business Analyst": {
        "core_skills": {"sql", "data analysis", "power bi", "excel"},
        "bonus_skills": {"tableau", "python", "pandas"},
        "icon": "📈",
        "description": "Drive data-informed business decisions",
    },
    # ── Multi-domain career paths ─────────────────────────────────────────
    "Healthcare Data Analyst": {
        "core_skills": {"python", "data analysis", "sql", "biostatistics", "r"},
        "bonus_skills": {"machine learning", "ehr", "fhir", "hipaa", "clinical data", "excel"},
        "icon": "🏥",
        "description": "Analyze clinical and patient data to improve healthcare outcomes",
    },
    "Agricultural Data Scientist": {
        "core_skills": {"python", "machine learning", "gis", "data analysis", "remote sensing"},
        "bonus_skills": {"iot", "computer vision", "sql", "deep learning", "pandas"},
        "icon": "🌾",
        "description": "Use AI and geospatial data to optimize agriculture and crop management",
    },
    "Management Consultant": {
        "core_skills": {"excel", "data analysis", "communication", "financial modeling", "powerpoint"},
        "bonus_skills": {"sql", "tableau", "power bi", "python", "accounting"},
        "icon": "💼",
        "description": "Advise organizations on strategy, operations, and performance improvement",
    },
    "Public Policy Analyst": {
        "core_skills": {"data analysis", "research", "statistics", "report writing", "excel"},
        "bonus_skills": {"python", "sql", "gis", "communication"},
        "icon": "🏛️",
        "description": "Research and evaluate government policies using data-driven approaches",
    },
}


def predict_career_paths(profile) -> List[Dict[str, Any]]:
    """
    Predict top career paths based on student's skill profile.

    Returns list of:
    {
        "career": "Data Scientist",
        "confidence": 78,
        "icon": "📊",
        "description": "...",
        "matching_skills": ["python", "pandas"],
        "skills_to_learn": ["machine learning", "numpy"]
    }
    """
    student_skills = set()
    if profile:
        for field in [profile.skills, profile.resume_skills, profile.interests]:
            if field:
                for s in field.split(","):
                    student_skills.add(s.strip().lower())

    if not student_skills:
        return []

    results = []
    for career, spec in CAREER_PATHS.items():
        core = spec["core_skills"]
        bonus = spec["bonus_skills"]
        all_skills = core | bonus

        core_match = student_skills & core
        bonus_match = student_skills & bonus

        # Weighted confidence: core skills matter more
        core_weight = 0.7
        bonus_weight = 0.3
        core_score = (len(core_match) / max(1, len(core))) * core_weight
        bonus_score = (len(bonus_match) / max(1, len(bonus))) * bonus_weight

        confidence = round((core_score + bonus_score) * 100)

        if confidence < 10:
            continue

        skills_to_learn = sorted((core - student_skills) | (bonus - student_skills))[:5]

        results.append({
            "career": career,
            "confidence": min(confidence, 99),
            "icon": spec["icon"],
            "description": spec["description"],
            "matching_skills": sorted(core_match | bonus_match),
            "skills_to_learn": skills_to_learn,
        })

    results.sort(key=lambda x: x["confidence"], reverse=True)
    return results[:5]


def compute_success_probability(
    profile,
    internship,
    content_score: float = 0.0,
) -> int:
    """
    Compute internship success probability (0–99%).

    Factors:
    - Skill match (50%)
    - Domain alignment (20%)
    - CGPA (15%)
    - Profile completeness (15%)
    """
    score = 0.0

    # 1. Skill match (50% weight)
    score += content_score * 50

    # 2. Domain alignment (20%)
    pref_domain = (profile.preferred_domain or "").lower() if profile else ""
    intern_domain = (internship.domain or "").lower()
    if pref_domain and pref_domain in intern_domain:
        score += 20
    elif pref_domain:
        score += 5  # At least they have a preference

    # 3. CGPA (15%)
    cgpa = profile.cgpa if profile else 0.0
    cgpa_score = min(15, max(0, (cgpa / 10.0) * 15))
    score += cgpa_score

    # 4. Profile completeness (15%)
    completeness = 0
    if profile:
        if profile.full_name: completeness += 2
        if profile.university: completeness += 2
        if profile.degree: completeness += 2
        if profile.skills: completeness += 3
        if profile.resume_path: completeness += 3
        if profile.bio: completeness += 1.5
        if profile.preferred_domain: completeness += 1.5
    score += completeness

    return min(99, max(1, round(score)))
