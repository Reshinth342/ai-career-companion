"""
Resume Parser — extracts skills from PDF resumes using keyword matching.
Falls back gracefully if PyPDF2 or spaCy is unavailable.
"""
import re
from typing import List

# Comprehensive skill keyword dictionary
SKILL_KEYWORDS = {
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
    "kotlin", "swift", "ruby", "php", "scala", "r", "matlab", "dart",
    # Web / Frontend
    "html", "css", "react", "angular", "vue", "nextjs", "tailwind", "bootstrap",
    "jquery", "sass", "webpack", "vite", "redux",
    # Backend / Frameworks
    "node.js", "nodejs", "fastapi", "django", "flask", "spring", "express",
    "laravel", "rails", "graphql", "rest api", "restful",
    # Data / ML / AI
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "tensorflow", "pytorch", "keras", "scikit-learn",
    "pandas", "numpy", "matplotlib", "seaborn", "opencv",
    "neural network", "bert", "transformers", "llm",
    # Data Engineering
    "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
    "apache spark", "hadoop", "kafka", "airflow", "dbt",
    # Cloud / DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible",
    "ci/cd", "jenkins", "github actions", "linux", "bash", "git",
    # Mobile
    "android", "ios", "flutter", "react native", "xamarin",
    # Other
    "agile", "scrum", "jira", "figma", "ui/ux", "photoshop",
    "data analysis", "data visualization", "tableau", "power bi",
    "blockchain", "solidity", "cybersecurity", "penetration testing",
    "selenium", "junit", "pytest", "unit testing",
}


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract raw text from a PDF file."""
    try:
        import PyPDF2
        text = ""
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text
    except Exception as e:
        print(f"[ResumeParser] PDF extraction failed: {e}")
        return ""


def extract_skills_from_text(text: str) -> List[str]:
    """Extract skills from text using keyword matching."""
    text_lower = text.lower()
    found_skills = []
    for skill in SKILL_KEYWORDS:
        # Use word boundary matching for short keywords
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    return sorted(set(found_skills))


def extract_skills_from_pdf(pdf_path: str) -> List[str]:
    """Main function: extract skills from a PDF resume."""
    text = extract_text_from_pdf(pdf_path)
    if not text:
        return []
    return extract_skills_from_text(text)
