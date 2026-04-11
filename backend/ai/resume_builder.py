"""
AI Resume Builder — Generates professional ATS-optimized resumes.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Builds structured resume HTML from profile data.
Computes ATS compatibility score (0–100).
"""
from typing import Dict, Any, List, Optional
import html


def _esc(text: str) -> str:
    return html.escape(str(text)) if text else ""


def generate_resume_html(
    full_name: str = "",
    email: str = "",
    university: str = "",
    degree: str = "",
    cgpa: float = 0.0,
    skills: str = "",
    interests: str = "",
    preferred_domain: str = "",
    bio: str = "",
    experience: str = "",
    projects: str = "",
    certifications: str = "",
) -> str:
    """Generate a professional, ATS-friendly resume as clean HTML."""

    skills_list = [s.strip() for s in skills.split(",") if s.strip()] if skills else []
    interests_list = [s.strip() for s in interests.split(",") if s.strip()] if interests else []

    sections = []

    # Header
    sections.append(f"""
    <div class="resume-header">
        <h1 class="resume-name">{_esc(full_name) or "Your Name"}</h1>
        <div class="resume-contact">
            {f'<span>{_esc(email)}</span>' if email else ''}
            {f'<span>•</span><span>{_esc(preferred_domain)}</span>' if preferred_domain else ''}
        </div>
    </div>""")

    # Professional Summary
    if bio:
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Professional Summary</h2>
        <p>{_esc(bio)}</p>
    </div>""")

    # Education
    if university or degree:
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Education</h2>
        <div class="resume-entry">
            <div class="resume-entry-header">
                <strong>{_esc(degree) or "Degree"}</strong>
                {f'<span>CGPA: {cgpa}</span>' if cgpa > 0 else ''}
            </div>
            <div class="resume-entry-sub">{_esc(university) or "University"}</div>
        </div>
    </div>""")

    # Skills
    if skills_list:
        skills_html = " ".join(f'<span class="resume-skill">{_esc(s)}</span>' for s in skills_list)
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Technical Skills</h2>
        <div class="resume-skills-grid">{skills_html}</div>
    </div>""")

    # Experience
    if experience:
        exp_entries = [e.strip() for e in experience.split("\n") if e.strip()]
        exp_html = ""
        for entry in exp_entries:
            exp_html += f'<div class="resume-entry"><p>{_esc(entry)}</p></div>'
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Experience</h2>
        {exp_html}
    </div>""")

    # Projects
    if projects:
        proj_entries = [p.strip() for p in projects.split("\n") if p.strip()]
        proj_html = ""
        for entry in proj_entries:
            proj_html += f'<div class="resume-entry"><p>{_esc(entry)}</p></div>'
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Projects</h2>
        {proj_html}
    </div>""")

    # Certifications
    if certifications:
        cert_entries = [c.strip() for c in certifications.split("\n") if c.strip()]
        cert_html = ""
        for entry in cert_entries:
            cert_html += f'<div class="resume-entry"><p>{_esc(entry)}</p></div>'
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Certifications</h2>
        {cert_html}
    </div>""")

    # Interests
    if interests_list:
        int_html = ", ".join(_esc(i) for i in interests_list)
        sections.append(f"""
    <div class="resume-section">
        <h2 class="resume-section-title">Interests</h2>
        <p>{int_html}</p>
    </div>""")

    return "\n".join(sections)


def compute_ats_score(
    full_name: str = "",
    email: str = "",
    university: str = "",
    degree: str = "",
    cgpa: float = 0.0,
    skills: str = "",
    bio: str = "",
    experience: str = "",
    projects: str = "",
    certifications: str = "",
    resume_skills: str = "",
) -> Dict[str, Any]:
    """
    Compute an ATS compatibility score (0–100) with detailed breakdown.

    Factors:
    - Contact info completeness (15 pts)
    - Education section (15 pts)
    - Skills section (20 pts)
    - Experience section (20 pts)
    - Projects section (15 pts)
    - Professional summary (10 pts)
    - Certifications (5 pts)
    """
    breakdown = {}
    total = 0

    # Contact (15)
    contact_score = 0
    if full_name: contact_score += 8
    if email: contact_score += 7
    breakdown["contact_info"] = {"score": contact_score, "max": 15}
    total += contact_score

    # Education (15)
    edu_score = 0
    if university: edu_score += 5
    if degree: edu_score += 5
    if cgpa > 0: edu_score += 5
    breakdown["education"] = {"score": edu_score, "max": 15}
    total += edu_score

    # Skills (20)
    all_skills = set()
    for field in [skills, resume_skills]:
        if field:
            for s in field.split(","):
                if s.strip():
                    all_skills.add(s.strip().lower())
    skill_count = len(all_skills)
    skill_score = min(20, skill_count * 3)
    breakdown["skills"] = {"score": skill_score, "max": 20, "count": skill_count}
    total += skill_score

    # Experience (20)
    exp_lines = len([e for e in (experience or "").split("\n") if e.strip()]) if experience else 0
    exp_score = min(20, exp_lines * 7)
    breakdown["experience"] = {"score": exp_score, "max": 20, "entries": exp_lines}
    total += exp_score

    # Projects (15)
    proj_lines = len([p for p in (projects or "").split("\n") if p.strip()]) if projects else 0
    proj_score = min(15, proj_lines * 5)
    breakdown["projects"] = {"score": proj_score, "max": 15, "entries": proj_lines}
    total += proj_score

    # Summary (10)
    bio_len = len(bio or "")
    bio_score = min(10, int(bio_len / 15)) if bio_len > 0 else 0
    breakdown["summary"] = {"score": bio_score, "max": 10}
    total += bio_score

    # Certifications (5)
    cert_lines = len([c for c in (certifications or "").split("\n") if c.strip()]) if certifications else 0
    cert_score = min(5, cert_lines * 3)
    breakdown["certifications"] = {"score": cert_score, "max": 5}
    total += cert_score

    total = min(100, total)

    # Suggestions
    suggestions = []
    if not full_name:
        suggestions.append("Add your full name")
    if not email:
        suggestions.append("Add your email address")
    if skill_count < 5:
        suggestions.append(f"Add more skills (you have {skill_count}, aim for 6+)")
    if not experience:
        suggestions.append("Add work experience or internship details")
    if not projects:
        suggestions.append("Add project descriptions to stand out")
    if not bio:
        suggestions.append("Write a professional summary (2-3 sentences)")
    if not certifications:
        suggestions.append("Add certifications to boost credibility")
    if cgpa == 0:
        suggestions.append("Add your CGPA/GPA if it's 7.0+")

    grade = "Excellent" if total >= 80 else "Good" if total >= 60 else "Fair" if total >= 40 else "Needs Work"

    return {
        "score": total,
        "grade": grade,
        "breakdown": breakdown,
        "suggestions": suggestions,
    }


def enhance_resume(
    full_name: str = "",
    bio: str = "",
    skills: str = "",
    preferred_domain: str = "",
) -> Dict[str, Any]:
    """
    One-click resume improvement suggestions.
    Returns enhanced summary, keyword suggestions, and impact tips.
    """
    # Generate enhanced summary
    domain = preferred_domain or "technology"
    skill_list = [s.strip() for s in skills.split(",") if s.strip()][:5] if skills else []
    skill_text = ", ".join(skill_list) if skill_list else "various technologies"

    if bio and len(bio) > 20:
        enhanced_summary = (
            f"Results-driven {domain} professional with hands-on experience in {skill_text}. "
            f"{bio.rstrip('.')}. Passionate about leveraging technology to solve real-world problems "
            f"and continuously expanding technical expertise through projects and self-learning."
        )
    else:
        enhanced_summary = (
            f"Motivated {domain} enthusiast with a strong foundation in {skill_text}. "
            f"Eager to apply academic knowledge and project experience to real-world challenges. "
            f"Proven ability to learn quickly, collaborate effectively, and deliver quality results."
        )

    # Keyword suggestions based on domain
    domain_keywords = {
        "Machine Learning": ["TensorFlow", "PyTorch", "Scikit-learn", "Deep Learning", "NLP", "Computer Vision", "MLOps"],
        "Data Science": ["SQL", "Tableau", "Statistical Analysis", "A/B Testing", "Data Pipeline", "ETL"],
        "Software Development": ["Agile", "CI/CD", "Unit Testing", "Code Review", "Git", "Design Patterns"],
        "Frontend Development": ["React", "TypeScript", "Responsive Design", "Accessibility", "Performance Optimization"],
        "Backend Development": ["REST API", "Microservices", "Docker", "Database Design", "Caching", "Security"],
        "Cybersecurity": ["Penetration Testing", "SIEM", "Incident Response", "OWASP", "Compliance"],
        "Cloud Computing": ["AWS", "Terraform", "Kubernetes", "Serverless", "Infrastructure as Code"],
    }
    keywords = domain_keywords.get(domain, ["Problem Solving", "Team Collaboration", "Agile", "Git", "Testing"])

    impact_tips = [
        "Replace 'Worked on' with action verbs: Built, Developed, Designed, Implemented, Optimized",
        "Add metrics: 'Improved API response time by 40%' instead of 'Made it faster'",
        "Start bullets with achievements, not responsibilities",
        "Use present tense for current roles, past tense for previous ones",
        "Include links to live projects, GitHub repos, or deployed demos",
    ]

    overall_tips = [
        "Keep resume to 1 page (students/freshers) or 2 pages max",
        "Use a clean, ATS-friendly format without tables or images",
        "Tailor your resume for each application using job description keywords",
        f"Highlight {domain}-related projects prominently",
        "Add a 'Projects' section — it matters more than GPA for tech roles",
    ]

    return {
        "enhanced_summary": enhanced_summary,
        "keyword_suggestions": keywords,
        "impact_tips": impact_tips,
        "overall_tips": overall_tips,
    }
