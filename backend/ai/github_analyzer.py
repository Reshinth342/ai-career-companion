"""
GitHub Analyzer
━━━━━━━━━━━━━━━
Fetches public GitHub repos and extracts languages/skills.
Uses GitHub public API (no auth needed for public repos).
"""
from typing import Dict, Any, List
import urllib.request
import json


LANGUAGE_TO_SKILLS = {
    "Python": ["Python"],
    "JavaScript": ["JavaScript"],
    "TypeScript": ["TypeScript", "JavaScript"],
    "Java": ["Java"],
    "C++": ["C++"],
    "C#": ["C#", ".NET"],
    "Go": ["Go"],
    "Rust": ["Rust"],
    "Ruby": ["Ruby"],
    "PHP": ["PHP"],
    "Swift": ["Swift", "iOS"],
    "Kotlin": ["Kotlin", "Android"],
    "Dart": ["Dart", "Flutter"],
    "HTML": ["HTML", "Web Development"],
    "CSS": ["CSS", "Web Development"],
    "Shell": ["Linux", "Shell Scripting"],
    "Jupyter Notebook": ["Data Science", "Python", "Machine Learning"],
    "R": ["R", "Statistics"],
    "Scala": ["Scala", "Big Data"],
    "Dockerfile": ["Docker", "DevOps"],
    "HCL": ["Terraform", "Infrastructure as Code"],
}

REPO_SIGNALS = {
    "machine-learning": ["Machine Learning"],
    "deep-learning": ["Deep Learning", "Neural Networks"],
    "data-science": ["Data Science"],
    "react": ["React"],
    "nextjs": ["Next.js", "React"],
    "flask": ["Flask", "Python", "Web Development"],
    "fastapi": ["FastAPI", "Python", "REST API"],
    "django": ["Django", "Python"],
    "express": ["Express", "Node.js"],
    "docker": ["Docker", "DevOps"],
    "kubernetes": ["Kubernetes", "DevOps"],
    "terraform": ["Terraform", "Infrastructure as Code"],
    "api": ["REST API"],
    "web": ["Web Development"],
    "mobile": ["Mobile Development"],
    "ios": ["iOS", "Swift"],
    "android": ["Android", "Kotlin"],
    "flutter": ["Flutter", "Dart"],
    "nlp": ["NLP", "Machine Learning"],
    "cv": ["Computer Vision"],
    "blockchain": ["Blockchain"],
}


def analyze_github(username: str) -> Dict[str, Any]:
    """
    Analyze a GitHub user's public profile and repos.
    Extracts languages, skills, and activity metrics.
    """
    try:
        # Fetch user profile
        user_url = f"https://api.github.com/users/{username}"
        req = urllib.request.Request(user_url, headers={"Accept": "application/vnd.github.v3+json", "User-Agent": "CareerOS"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            user_data = json.loads(resp.read().decode())

        # Fetch repos (sorted by updated)
        repos_url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30"
        req2 = urllib.request.Request(repos_url, headers={"Accept": "application/vnd.github.v3+json", "User-Agent": "CareerOS"})
        with urllib.request.urlopen(req2, timeout=10) as resp2:
            repos = json.loads(resp2.read().decode())

    except Exception as e:
        return {
            "error": f"Could not fetch GitHub data for '{username}': {str(e)}",
            "username": username,
        }

    # Extract languages
    language_counts = {}
    total_stars = 0
    total_forks = 0
    skills = set()
    topics = set()

    for repo in repos:
        if repo.get("fork"):
            continue  # skip forks

        lang = repo.get("language")
        if lang:
            language_counts[lang] = language_counts.get(lang, 0) + 1
            for skill in LANGUAGE_TO_SKILLS.get(lang, []):
                skills.add(skill)

        total_stars += repo.get("stargazers_count", 0)
        total_forks += repo.get("forks_count", 0)

        # Analyze repo name and description for skill signals
        name_lower = (repo.get("name", "") or "").lower()
        desc_lower = (repo.get("description", "") or "").lower()
        combined = name_lower + " " + desc_lower

        for signal, signal_skills in REPO_SIGNALS.items():
            if signal in combined:
                for s in signal_skills:
                    skills.add(s)

        # Collect topics
        for topic in repo.get("topics", []):
            topics.add(topic)

    # Sort languages by usage
    sorted_langs = sorted(language_counts.items(), key=lambda x: x[1], reverse=True)

    # Activity level
    repo_count = len([r for r in repos if not r.get("fork")])
    if repo_count >= 15:
        activity = "Very Active 🔥"
    elif repo_count >= 8:
        activity = "Active ✅"
    elif repo_count >= 3:
        activity = "Moderate 🟡"
    else:
        activity = "Getting Started 🌱"

    return {
        "username": username,
        "name": user_data.get("name", username),
        "avatar_url": user_data.get("avatar_url", ""),
        "bio": user_data.get("bio", ""),
        "public_repos": user_data.get("public_repos", 0),
        "followers": user_data.get("followers", 0),
        "languages": [{"language": l, "repo_count": c} for l, c in sorted_langs],
        "extracted_skills": sorted(list(skills)),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "activity_level": activity,
        "topics": sorted(list(topics))[:20],
        "skill_summary": f"Found {len(skills)} skills across {repo_count} repos using {len(sorted_langs)} languages.",
    }
