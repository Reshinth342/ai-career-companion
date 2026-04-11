"""
Project Idea Generator
━━━━━━━━━━━━━━━━━━━━━━
Suggests project ideas based on skills and target domain.
"""
from typing import Dict, Any


PROJECT_CATALOG = {
    "Machine Learning": [
        {"title": "Movie Recommendation System", "description": "Collaborative filtering engine using MovieLens dataset for personalized suggestions.", "difficulty": "beginner", "tech_stack": ["Python", "Pandas", "Scikit-learn"], "learning_outcomes": ["Data preprocessing", "Similarity algorithms", "Model evaluation"], "estimated_time": "2 weeks"},
        {"title": "Sentiment Analysis Dashboard", "description": "NLP-powered sentiment analyzer with live trend dashboard.", "difficulty": "intermediate", "tech_stack": ["Python", "NLTK", "Streamlit", "Plotly"], "learning_outcomes": ["NLP pipelines", "Text classification", "Visualization"], "estimated_time": "3 weeks"},
        {"title": "End-to-End MLOps Pipeline", "description": "Complete ML pipeline: data → training → deployment → monitoring with CI/CD.", "difficulty": "advanced", "tech_stack": ["Python", "MLflow", "Docker", "FastAPI"], "learning_outcomes": ["MLOps", "Model serving", "Monitoring"], "estimated_time": "5 weeks"},
    ],
    "Data Science": [
        {"title": "COVID-19 Data Explorer", "description": "Interactive dashboard visualizing global health trends with filters and predictions.", "difficulty": "beginner", "tech_stack": ["Python", "Pandas", "Plotly", "Streamlit"], "learning_outcomes": ["Data cleaning", "EDA", "Visualization"], "estimated_time": "2 weeks"},
        {"title": "Customer Segmentation", "description": "K-Means clustering on e-commerce data for marketing insights.", "difficulty": "intermediate", "tech_stack": ["Python", "Scikit-learn", "Pandas"], "learning_outcomes": ["Clustering", "Feature scaling", "Business insights"], "estimated_time": "2 weeks"},
        {"title": "Stock Market Analyzer", "description": "Live stock data analysis with technical indicators and trend predictions.", "difficulty": "advanced", "tech_stack": ["Python", "yfinance", "LSTM", "Streamlit"], "learning_outcomes": ["Time series", "Financial data", "Predictions"], "estimated_time": "4 weeks"},
    ],
    "Full Stack Development": [
        {"title": "Portfolio Website", "description": "Modern responsive portfolio with dark/light mode and project showcase.", "difficulty": "beginner", "tech_stack": ["HTML", "CSS", "JavaScript"], "learning_outcomes": ["Responsive design", "Animations", "DOM"], "estimated_time": "1 week"},
        {"title": "Task Manager (Trello Clone)", "description": "Kanban board with drag-and-drop, auth, and real-time updates.", "difficulty": "intermediate", "tech_stack": ["React", "Node.js", "MongoDB", "Socket.io"], "learning_outcomes": ["CRUD", "Authentication", "Real-time"], "estimated_time": "4 weeks"},
        {"title": "E-Commerce Platform", "description": "Full shopping app with catalog, cart, Stripe payments, and admin panel.", "difficulty": "advanced", "tech_stack": ["React", "Node.js", "PostgreSQL", "Stripe"], "learning_outcomes": ["Payments", "DB design", "Security"], "estimated_time": "6 weeks"},
    ],
    "Cybersecurity": [
        {"title": "Password Strength Analyzer", "description": "Tool to check password strength and suggest improvements.", "difficulty": "beginner", "tech_stack": ["Python", "Regex"], "learning_outcomes": ["Security basics", "Pattern matching"], "estimated_time": "1 week"},
        {"title": "Network Vulnerability Scanner", "description": "Automated network scanner for open ports and known vulnerabilities.", "difficulty": "intermediate", "tech_stack": ["Python", "Nmap", "Scapy"], "learning_outcomes": ["Network scanning", "Vulnerability assessment"], "estimated_time": "3 weeks"},
    ],
    "Mobile Development": [
        {"title": "Weather App", "description": "Beautiful weather app with location-based forecasts and animated icons.", "difficulty": "beginner", "tech_stack": ["Flutter", "Dart", "OpenWeather API"], "learning_outcomes": ["API integration", "UI design"], "estimated_time": "2 weeks"},
        {"title": "Expense Tracker", "description": "Personal finance app with categories, budget goals, and charts.", "difficulty": "intermediate", "tech_stack": ["Flutter", "Firebase", "Charts"], "learning_outcomes": ["Firebase", "Data visualization"], "estimated_time": "3 weeks"},
    ],
    "Cloud Computing": [
        {"title": "Static Site with CI/CD", "description": "Deploy a static site to S3/CloudFront with GitHub Actions.", "difficulty": "beginner", "tech_stack": ["AWS S3", "CloudFront", "GitHub Actions"], "learning_outcomes": ["Cloud hosting", "CI/CD"], "estimated_time": "1 week"},
        {"title": "Serverless REST API", "description": "Serverless API with Lambda, API Gateway, and DynamoDB.", "difficulty": "intermediate", "tech_stack": ["AWS Lambda", "API Gateway", "DynamoDB"], "learning_outcomes": ["Serverless", "NoSQL", "IaC"], "estimated_time": "3 weeks"},
    ],
}

SKILL_TO_DOMAIN = {
    "python": "Machine Learning", "machine learning": "Machine Learning",
    "tensorflow": "Machine Learning", "pytorch": "Machine Learning",
    "pandas": "Data Science", "sql": "Data Science",
    "react": "Full Stack Development", "javascript": "Full Stack Development",
    "node.js": "Full Stack Development", "html": "Full Stack Development",
    "flutter": "Mobile Development", "dart": "Mobile Development",
    "cybersecurity": "Cybersecurity", "linux": "Cybersecurity",
    "aws": "Cloud Computing", "docker": "Cloud Computing",
}


def generate_project_ideas(profile=None) -> Dict[str, Any]:
    domain = (profile.preferred_domain or "") if profile else ""
    student_skills = set()
    if profile:
        for field in [profile.skills, profile.resume_skills, profile.interests]:
            if field:
                for s in field.split(","):
                    student_skills.add(s.strip().lower())

    matched_domain = None
    for key in PROJECT_CATALOG:
        if domain.lower() in key.lower() or key.lower() in domain.lower():
            matched_domain = key
            break

    projects = []
    if matched_domain:
        projects.extend(PROJECT_CATALOG[matched_domain])

    added = {matched_domain} if matched_domain else set()
    for skill in student_skills:
        rel = SKILL_TO_DOMAIN.get(skill)
        if rel and rel not in added:
            added.add(rel)
            projects.extend(PROJECT_CATALOG.get(rel, [])[:2])

    if not projects:
        for dp in PROJECT_CATALOG.values():
            projects.append(dp[0])

    seen, unique = set(), []
    for p in projects:
        if p["title"] not in seen:
            seen.add(p["title"])
            unique.append(p)

    order = {"beginner": 0, "intermediate": 1, "advanced": 2}
    unique.sort(key=lambda x: order.get(x["difficulty"], 1))
    return {"projects": unique[:12]}
