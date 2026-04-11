"""
Skill Gap Analyzer
━━━━━━━━━━━━━━━━━━
Analyzes student skills against top internship requirements
in their preferred/related domains. Identifies missing skills,
computes readiness scores, and suggests learning resources.
"""
from typing import List, Dict, Any
from collections import Counter
from sqlalchemy.orm import Session
import models


# Free learning resources mapped to common skills
LEARNING_RESOURCES = {
    "python": {"name": "Python for Everybody", "url": "https://www.coursera.org/specializations/python", "platform": "Coursera"},
    "machine learning": {"name": "Machine Learning Specialization", "url": "https://www.coursera.org/specializations/machine-learning-introduction", "platform": "Coursera"},
    "deep learning": {"name": "Deep Learning Specialization", "url": "https://www.coursera.org/specializations/deep-learning", "platform": "Coursera"},
    "tensorflow": {"name": "TensorFlow Developer Certificate", "url": "https://www.coursera.org/professional-certificates/tensorflow-in-practice", "platform": "Coursera"},
    "pytorch": {"name": "PyTorch Tutorials", "url": "https://pytorch.org/tutorials/", "platform": "PyTorch.org"},
    "react": {"name": "React — Full Course", "url": "https://www.freecodecamp.org/learn/front-end-development-libraries/#react", "platform": "freeCodeCamp"},
    "javascript": {"name": "JavaScript Algorithms", "url": "https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/", "platform": "freeCodeCamp"},
    "typescript": {"name": "TypeScript Handbook", "url": "https://www.typescriptlang.org/docs/handbook/", "platform": "TypeScript.org"},
    "sql": {"name": "SQL for Data Science", "url": "https://www.coursera.org/learn/sql-for-data-science", "platform": "Coursera"},
    "docker": {"name": "Docker for Beginners", "url": "https://docker-curriculum.com/", "platform": "docker-curriculum.com"},
    "kubernetes": {"name": "Kubernetes Basics", "url": "https://kubernetes.io/docs/tutorials/kubernetes-basics/", "platform": "Kubernetes.io"},
    "aws": {"name": "AWS Cloud Practitioner", "url": "https://www.coursera.org/professional-certificates/aws-cloud-technology-consultant", "platform": "Coursera"},
    "git": {"name": "Git & GitHub Crash Course", "url": "https://www.freecodecamp.org/news/git-and-github-crash-course/", "platform": "freeCodeCamp"},
    "nlp": {"name": "NLP Specialization", "url": "https://www.coursera.org/specializations/natural-language-processing", "platform": "Coursera"},
    "java": {"name": "Java Programming", "url": "https://www.coursera.org/specializations/java-programming", "platform": "Coursera"},
    "c++": {"name": "C++ for Programmers", "url": "https://www.udacity.com/course/c-plus-plus-for-programmers--ud210", "platform": "Udacity"},
    "flutter": {"name": "Flutter Development Bootcamp", "url": "https://flutter.dev/learn", "platform": "Flutter.dev"},
    "data analysis": {"name": "Google Data Analytics", "url": "https://www.coursera.org/professional-certificates/google-data-analytics", "platform": "Coursera"},
    "pandas": {"name": "Data Analysis with Pandas", "url": "https://www.kaggle.com/learn/pandas", "platform": "Kaggle"},
    "numpy": {"name": "NumPy Fundamentals", "url": "https://numpy.org/doc/stable/user/absolute_beginners.html", "platform": "NumPy.org"},
    "computer vision": {"name": "OpenCV Bootcamp", "url": "https://opencv.org/university/free-opencv-course/", "platform": "OpenCV.org"},
    "cybersecurity": {"name": "Cybersecurity Fundamentals", "url": "https://www.coursera.org/professional-certificates/google-cybersecurity", "platform": "Coursera"},
    "html": {"name": "Responsive Web Design", "url": "https://www.freecodecamp.org/learn/2022/responsive-web-design/", "platform": "freeCodeCamp"},
    "css": {"name": "Responsive Web Design", "url": "https://www.freecodecamp.org/learn/2022/responsive-web-design/", "platform": "freeCodeCamp"},
    "node.js": {"name": "Node.js — Full Course", "url": "https://www.freecodecamp.org/news/free-8-hour-node-express-course/", "platform": "freeCodeCamp"},
    "rest api": {"name": "REST API Design", "url": "https://restfulapi.net/", "platform": "restfulapi.net"},
    "mongodb": {"name": "MongoDB University", "url": "https://learn.mongodb.com/", "platform": "MongoDB"},
    "redis": {"name": "Redis University", "url": "https://university.redis.com/", "platform": "Redis"},
    "linux": {"name": "Linux Command Line", "url": "https://www.freecodecamp.org/news/the-linux-commands-handbook/", "platform": "freeCodeCamp"},
    # ── Medical / Healthcare ──────────────────────────────────────────────
    "biostatistics": {"name": "Biostatistics for Health Sciences", "url": "https://www.coursera.org/learn/biostatistics", "platform": "Coursera"},
    "r": {"name": "R Programming", "url": "https://www.coursera.org/learn/r-programming", "platform": "Coursera"},
    "ehr": {"name": "Health Informatics Fundamentals", "url": "https://www.coursera.org/learn/health-informatics", "platform": "Coursera"},
    "hipaa": {"name": "HIPAA Compliance Training", "url": "https://www.hhs.gov/hipaa/index.html", "platform": "HHS.gov"},
    # ── Agriculture ───────────────────────────────────────────────────────
    "gis": {"name": "GIS & Remote Sensing", "url": "https://www.coursera.org/learn/gis", "platform": "Coursera"},
    "remote sensing": {"name": "Remote Sensing for Agriculture", "url": "https://www.coursera.org/learn/remote-sensing", "platform": "Coursera"},
    "iot": {"name": "IoT Specialization", "url": "https://www.coursera.org/specializations/iot", "platform": "Coursera"},
    # ── Business / Management ─────────────────────────────────────────────
    "excel": {"name": "Excel Skills for Business", "url": "https://www.coursera.org/specializations/excel", "platform": "Coursera"},
    "financial modeling": {"name": "Financial Modeling Fundamentals", "url": "https://www.coursera.org/learn/financial-modeling", "platform": "Coursera"},
    "communication": {"name": "Business Communication", "url": "https://www.coursera.org/learn/wharton-communication", "platform": "Coursera"},
    "powerpoint": {"name": "Effective Presentations", "url": "https://www.coursera.org/learn/presentations", "platform": "Coursera"},
    "accounting": {"name": "Intro to Financial Accounting", "url": "https://www.coursera.org/learn/wharton-accounting", "platform": "Coursera"},
    # ── Government / Public Policy ────────────────────────────────────────
    "statistics": {"name": "Statistics with R", "url": "https://www.coursera.org/specializations/statistics", "platform": "Coursera"},
    "research": {"name": "Research Methods", "url": "https://www.coursera.org/learn/research-methods", "platform": "Coursera"},
    "report writing": {"name": "Technical Writing", "url": "https://developers.google.com/tech-writing", "platform": "Google"},
}


def analyze_skill_gaps(profile, db: Session) -> Dict[str, Any]:
    """
    Analyze skill gaps for a student profile.

    Returns:
    {
        "student_skills": [...],
        "gap_skills": [{ "skill": "...", "demand_count": N, "resource": {...} }],
        "readiness_by_domain": { "Data Science": 75, ... },
        "overall_readiness": 68,
        "top_demand_skills": [{ "skill": "...", "count": N }]
    }
    """
    student_skills = set()
    if profile:
        for field in [profile.skills, profile.resume_skills]:
            if field:
                for s in field.split(","):
                    student_skills.add(s.strip().lower())

    # Get all approved internships
    internships = db.query(models.Internship).filter(
        models.Internship.is_approved == True
    ).all()

    # Count skill demand across all internships
    demand_counter: Counter = Counter()
    domain_skills: Dict[str, Counter] = {}

    for intern in internships:
        domain = (intern.domain or "General").strip()
        if domain not in domain_skills:
            domain_skills[domain] = Counter()

        for skill in (intern.requirements or "").split(","):
            s = skill.strip().lower()
            if s:
                demand_counter[s] += 1
                domain_skills[domain][s] += 1

    # Identify gap skills (in-demand but student doesn't have)
    gap_skills = []
    for skill, count in demand_counter.most_common(30):
        if skill not in student_skills:
            resource = LEARNING_RESOURCES.get(skill)
            gap_skills.append({
                "skill": skill,
                "demand_count": count,
                "resource": resource,
            })

    # Readiness per domain
    readiness_by_domain = {}
    for domain, skill_counts in domain_skills.items():
        domain_required = set(skill_counts.keys())
        if not domain_required:
            continue
        matched = student_skills & domain_required
        readiness = round(len(matched) / len(domain_required) * 100)
        readiness_by_domain[domain] = readiness

    overall = round(sum(readiness_by_domain.values()) / max(1, len(readiness_by_domain)))

    top_demand = [{"skill": s, "count": c} for s, c in demand_counter.most_common(15)]

    return {
        "student_skills": sorted(student_skills),
        "gap_skills": gap_skills[:15],
        "readiness_by_domain": readiness_by_domain,
        "overall_readiness": overall,
        "top_demand_skills": top_demand,
    }
