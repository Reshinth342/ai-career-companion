"""
Advanced Resume AI Engine — Modules 5-13
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. Domain-Adaptive Resume Builder
6. Resume Version Generator
7. AI Bullet Point Generator
9. AI Portfolio Generator
11. Recruiter Simulation Engine
12. Resume Personalization Engine
13. Multi-Language Resume Support
"""
from typing import Dict, Any, List
import random
import html as html_lib


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 5: Domain-Adaptive Resume Builder
# ══════════════════════════════════════════════════════════════════════════════

DOMAIN_TEMPLATES = {
    "IT": {
        "sections": ["summary", "skills", "projects", "experience", "education", "certifications", "github"],
        "section_labels": {"github": "GitHub & Open Source", "projects": "Technical Projects"},
        "tips": ["Highlight tech stack prominently", "Link to GitHub/portfolio", "Quantify performance improvements"],
        "keywords": ["Developed", "Deployed", "Optimized", "Architected", "Containerized", "APIs", "CI/CD"],
        "color": "#6c63ff",
    },
    "Medical": {
        "sections": ["summary", "clinical_experience", "education", "certifications", "skills", "research", "volunteering"],
        "section_labels": {"clinical_experience": "Clinical Experience", "research": "Research & Publications", "volunteering": "Community Service"},
        "tips": ["Emphasize clinical rotations", "Include certifications (BLS, ACLS)", "Mention patient outcomes"],
        "keywords": ["Diagnosed", "Treated", "Assessed", "Administered", "Coordinated care", "Patient outcomes"],
        "color": "#22c55e",
    },
    "Agriculture": {
        "sections": ["summary", "field_experience", "skills", "education", "certifications", "projects"],
        "section_labels": {"field_experience": "Field Work & Practical Experience"},
        "tips": ["Highlight crop yield improvements", "Mention modern farming techniques", "Include sustainable practices"],
        "keywords": ["Cultivated", "Implemented", "Yield improvement", "Soil management", "Crop rotation", "Irrigation"],
        "color": "#f59e0b",
    },
    "Government": {
        "sections": ["summary", "education", "exam_scores", "skills", "experience", "certifications", "achievements"],
        "section_labels": {"exam_scores": "Competitive Exam Scores", "achievements": "Awards & Achievements"},
        "tips": ["List exam scores (UPSC, TNPSC, SSC)", "Format education section prominently", "Include extracurricular leadership"],
        "keywords": ["Administered", "Managed", "Public service", "Policy", "Governance", "Compliance"],
        "color": "#8b5cf6",
    },
    "Business": {
        "sections": ["summary", "experience", "education", "skills", "leadership", "certifications", "projects"],
        "section_labels": {"leadership": "Leadership & Activities"},
        "tips": ["Quantify revenue/growth metrics", "Highlight leadership roles", "Include case competitions"],
        "keywords": ["Revenue", "Growth", "Strategy", "Market analysis", "ROI", "Client acquisition", "Stakeholder"],
        "color": "#3b82f6",
    },
}


def get_domain_template(domain: str) -> Dict[str, Any]:
    """Return domain-adaptive template configuration."""
    domain_upper = domain.strip().title() if domain else "IT"

    # Try exact match first, then partial
    template = DOMAIN_TEMPLATES.get(domain_upper)
    if not template:
        for key, val in DOMAIN_TEMPLATES.items():
            if key.lower() in domain.lower() or domain.lower() in key.lower():
                template = val
                domain_upper = key
                break

    if not template:
        template = DOMAIN_TEMPLATES["IT"]
        domain_upper = "IT"

    return {
        "domain": domain_upper,
        "sections": template["sections"],
        "section_labels": template["section_labels"],
        "tips": template["tips"],
        "keywords": template["keywords"],
        "color": template["color"],
        "available_domains": list(DOMAIN_TEMPLATES.keys()),
    }


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 6: Resume Version Generator
# ══════════════════════════════════════════════════════════════════════════════

VERSION_CONFIGS = {
    "internship": {
        "label": "Internship Resume",
        "icon": "🎓",
        "focus": "Academics, projects, skills, and eagerness to learn",
        "tips": [
            "Lead with education and relevant coursework",
            "Highlight projects and technical skills",
            "Show eagerness to learn and grow",
            "Keep to 1 page maximum",
        ],
        "summary_template": "Motivated {degree} student at {university} seeking an internship in {domain}. Skilled in {skills} with hands-on project experience. Eager to apply academic knowledge to real-world challenges and contribute to team success.",
        "sections_priority": ["education", "skills", "projects", "summary"],
    },
    "job": {
        "label": "Job Application Resume",
        "icon": "💼",
        "focus": "Experience, achievements, and measurable impact",
        "tips": [
            "Lead with professional experience",
            "Use metrics and quantified achievements",
            "Tailor skills to job description",
            "Include certifications and professional development",
        ],
        "summary_template": "Results-driven {domain} professional with expertise in {skills}. {degree} graduate from {university} with proven ability to deliver quality work. Seeking a full-time role to leverage technical skills and drive impactful outcomes.",
        "sections_priority": ["summary", "experience", "skills", "projects", "education"],
    },
    "higher_studies": {
        "label": "Higher Studies / Masters Resume",
        "icon": "📚",
        "focus": "Academic excellence, research, and intellectual curiosity",
        "tips": [
            "Lead with education and GPA",
            "Highlight research projects and publications",
            "Include academic awards and honors",
            "Mention relevant coursework",
        ],
        "summary_template": "Dedicated {degree} graduate from {university} with a CGPA of {cgpa}, seeking admission to a graduate program in {domain}. Strong foundation in {skills} with research experience and academic excellence. Passionate about advancing knowledge in the field.",
        "sections_priority": ["education", "summary", "research", "projects", "skills"],
    },
}


def generate_resume_versions(profile) -> Dict[str, Any]:
    """Generate multiple resume versions from a single profile."""
    skills_str = profile.skills or ""
    skills_list = [s.strip() for s in skills_str.split(",") if s.strip()][:4]
    skills_text = ", ".join(skills_list) if skills_list else "various technologies"

    versions = []
    for key, config in VERSION_CONFIGS.items():
        summary = config["summary_template"].format(
            degree=profile.degree or "student",
            university=profile.university or "university",
            domain=profile.preferred_domain or "technology",
            skills=skills_text,
            cgpa=profile.cgpa or "N/A",
        )
        versions.append({
            "version": key,
            "label": config["label"],
            "icon": config["icon"],
            "focus": config["focus"],
            "tips": config["tips"],
            "generated_summary": summary,
            "sections_priority": config["sections_priority"],
        })

    return {"versions": versions}


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 7: AI Bullet Point Generator
# ══════════════════════════════════════════════════════════════════════════════

ACTION_VERBS = [
    "Developed", "Designed", "Implemented", "Architected", "Built",
    "Optimized", "Automated", "Streamlined", "Engineered", "Created",
    "Led", "Managed", "Coordinated", "Launched", "Deployed",
    "Analyzed", "Researched", "Investigated", "Evaluated", "Assessed",
    "Improved", "Enhanced", "Increased", "Reduced", "Accelerated",
]

ENHANCEMENT_PATTERNS = [
    # (weak pattern, enhanced replacement)
    ("did a project", "Developed a comprehensive project"),
    ("made a website", "Designed and deployed a responsive web application"),
    ("worked on app", "Engineered a mobile application"),
    ("helped with", "Contributed to and facilitated"),
    ("was responsible for", "Spearheaded and managed"),
    ("used to", "Leveraged expertise in"),
    ("learned", "Acquired proficiency in"),
    ("good at", "Demonstrated strong competency in"),
    ("did work on", "Executed deliverables for"),
    ("worked on farming", "Implemented modern agricultural techniques to improve crop yield by 20%"),
    ("worked on data", "Analyzed large-scale datasets to extract actionable business insights"),
    ("worked on testing", "Designed and executed comprehensive test suites ensuring 95% code coverage"),
    ("coded", "Developed production-grade software"),
    ("studied", "Completed advanced coursework in"),
    ("managed team", "Led a cross-functional team of professionals"),
    ("fixed bugs", "Identified and resolved critical software defects, improving system stability"),
    ("wrote code", "Authored clean, maintainable, and well-documented code"),
    ("did research", "Conducted in-depth research and analysis"),
    ("made reports", "Generated comprehensive analytical reports for stakeholders"),
    ("worked in hospital", "Provided clinical care in a hospital setting"),
]

METRICS_SUGGESTIONS = [
    "by {n}%", "reducing costs by {n}%", "serving {n}+ users",
    "across {n} departments", "within a {n}-member team",
    "processing {n}+ records daily", "achieving {n}% accuracy",
    "resulting in {n}x performance improvement",
]


def enhance_bullet_points(texts: List[str], domain: str = "") -> Dict[str, Any]:
    """Convert basic text into professional resume bullet points."""
    results = []
    for text in texts[:10]:  # cap at 10
        original = text.strip()
        if not original:
            continue

        enhanced = original
        was_enhanced = False

        # Check for known weak patterns
        for weak, strong in ENHANCEMENT_PATTERNS:
            if weak.lower() in enhanced.lower():
                enhanced = enhanced.lower().replace(weak.lower(), strong)
                enhanced = enhanced[0].upper() + enhanced[1:]
                was_enhanced = True
                break

        # If not caught by patterns, add action verb prefix
        if not was_enhanced:
            words = enhanced.split()
            first = words[0].lower() if words else ""
            # Check if it already starts with an action verb
            starts_with_action = any(first == v.lower() for v in ACTION_VERBS)
            if not starts_with_action and len(words) > 2:
                verb = random.choice(ACTION_VERBS[:10])
                enhanced = f"{verb} {enhanced[0].lower()}{enhanced[1:]}"

        # Add metric suggestion
        metric = random.choice(METRICS_SUGGESTIONS).format(n=random.choice([15, 20, 25, 30, 40, 50, 3, 5, 10]))

        results.append({
            "original": original,
            "enhanced": enhanced,
            "metric_suggestion": f"Consider adding: {metric}",
            "action_verb_used": enhanced.split()[0] if enhanced else "",
        })

    return {"bullets": results, "total": len(results)}


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 9: AI Portfolio Generator
# ══════════════════════════════════════════════════════════════════════════════

def generate_portfolio_html(profile, email: str = "") -> str:
    """Generate a complete portfolio website HTML from resume data."""
    name = html_lib.escape(profile.full_name or "Student")
    uni = html_lib.escape(profile.university or "")
    degree = html_lib.escape(profile.degree or "")
    bio = html_lib.escape(profile.bio or "Passionate about technology and innovation.")
    domain = html_lib.escape(profile.preferred_domain or "Technology")
    skills = [s.strip() for s in (profile.skills or "").split(",") if s.strip()]
    interests = [s.strip() for s in (profile.interests or "").split(",") if s.strip()]
    email_esc = html_lib.escape(email)

    skills_html = "".join(f'<span class="port-skill">{html_lib.escape(s)}</span>' for s in skills)
    interests_html = "".join(f'<span class="port-interest">{html_lib.escape(i)}</span>' for i in interests)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{name} — Portfolio</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Segoe UI',sans-serif;background:#0a0a1a;color:#e0e0e0;min-height:100vh}}
.hero{{text-align:center;padding:5rem 2rem 3rem;background:linear-gradient(135deg,#0a0a1a 0%,#1a1040 50%,#0a0a1a 100%)}}
.hero h1{{font-size:2.8rem;font-weight:800;background:linear-gradient(135deg,#6c63ff,#00d4aa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:0.5rem}}
.hero .subtitle{{font-size:1.1rem;color:#a0a0b0;margin-bottom:0.3rem}}
.hero .bio{{max-width:600px;margin:1rem auto;color:#b0b0c0;line-height:1.6}}
.section{{max-width:800px;margin:0 auto;padding:2rem}}
.section h2{{font-size:1.5rem;font-weight:700;margin-bottom:1.25rem;color:#fff}}
.section h2::before{{content:'';display:inline-block;width:4px;height:1.2em;background:linear-gradient(180deg,#6c63ff,#00d4aa);border-radius:2px;margin-right:0.5rem;vertical-align:middle}}
.port-skill,.port-interest{{display:inline-block;padding:0.4rem 0.9rem;margin:0.25rem;border-radius:8px;font-size:0.85rem;font-weight:600}}
.port-skill{{background:rgba(108,99,255,0.15);color:#a29bfe;border:1px solid rgba(108,99,255,0.25)}}
.port-interest{{background:rgba(0,212,170,0.12);color:#00d4aa;border:1px solid rgba(0,212,170,0.2)}}
.info-grid{{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}}
.info-card{{background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);border-radius:14px;padding:1.5rem}}
.info-card h3{{font-size:1rem;color:#a0a0b0;margin-bottom:0.5rem}}
.info-card p{{font-size:1.1rem;font-weight:600;color:#fff}}
.footer{{text-align:center;padding:3rem;color:#606070;font-size:0.85rem}}
@media(max-width:600px){{.info-grid{{grid-template-columns:1fr}}.hero h1{{font-size:2rem}}}}
</style>
</head>
<body>
<div class="hero">
<h1>{name}</h1>
<div class="subtitle">{degree} · {uni}</div>
<div class="subtitle" style="color:#6c63ff;font-weight:600">{domain}</div>
<div class="bio">{bio}</div>
{f'<div style="margin-top:1rem;color:#a0a0b0">📧 {email_esc}</div>' if email_esc else ''}
</div>
<div class="section">
<h2>Technical Skills</h2>
<div>{skills_html}</div>
</div>
<div class="section">
<h2>Interests</h2>
<div>{interests_html}</div>
</div>
<div class="section">
<h2>About</h2>
<div class="info-grid">
<div class="info-card"><h3>🎓 Education</h3><p>{degree}</p><p style="color:#a0a0b0;font-size:0.9rem;font-weight:400">{uni}</p>{f'<p style="color:#00d4aa;font-size:0.9rem;margin-top:0.3rem">CGPA: {profile.cgpa}</p>' if profile.cgpa else ''}</div>
<div class="info-card"><h3>🎯 Focus Area</h3><p>{domain}</p></div>
</div>
</div>
<div class="footer">Built with ⚡ InternHub AI · Portfolio synced from resume data</div>
</body>
</html>"""


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 11: Recruiter Simulation Engine
# ══════════════════════════════════════════════════════════════════════════════

def simulate_recruiter_scan(
    full_name: str = "",
    email: str = "",
    university: str = "",
    degree: str = "",
    cgpa: float = 0.0,
    skills: str = "",
    bio: str = "",
    experience: str = "",
    projects: str = "",
    target_role: str = "",
) -> Dict[str, Any]:
    """
    Simulate a recruiter scanning the resume.
    Returns selection probability and detailed feedback.
    """
    score = 0
    factors = {}
    feedback = []

    # 1. First Impression (name + summary) — 15 pts
    first_impression = 0
    if full_name: first_impression += 5
    bio_words = len((bio or "").split())
    if bio_words >= 20: first_impression += 10
    elif bio_words >= 10: first_impression += 6
    elif bio_words > 0: first_impression += 3
    factors["first_impression"] = {"score": first_impression, "max": 15}
    score += first_impression
    if bio_words < 10:
        feedback.append("⚠️ Recruiter would skip — summary is too short or missing. Write 2-3 compelling sentences.")

    # 2. Education Signal — 15 pts
    edu_score = 0
    if university: edu_score += 5
    if degree: edu_score += 5
    if cgpa >= 8.0: edu_score += 5
    elif cgpa >= 7.0: edu_score += 3
    elif cgpa > 0: edu_score += 1
    factors["education"] = {"score": edu_score, "max": 15}
    score += edu_score

    # 3. Skills Relevance — 25 pts (highest weight — recruiters scan for keywords)
    skill_list = [s.strip().lower() for s in (skills or "").split(",") if s.strip()]
    skill_count = len(skill_list)
    skill_score = min(25, skill_count * 4)
    factors["skills_keywords"] = {"score": skill_score, "max": 25, "count": skill_count}
    score += skill_score
    if skill_count < 5:
        feedback.append(f"⚠️ Only {skill_count} skills listed — recruiters expect 6-10 relevant skills. Add more.")

    # 4. Experience & Projects — 25 pts
    exp_lines = len([e for e in (experience or "").split("\n") if e.strip()]) if experience else 0
    proj_lines = len([p for p in (projects or "").split("\n") if p.strip()]) if projects else 0
    work_score = min(15, exp_lines * 5) + min(10, proj_lines * 4)
    factors["experience_projects"] = {"score": work_score, "max": 25, "exp_entries": exp_lines, "proj_entries": proj_lines}
    score += work_score
    if exp_lines == 0 and proj_lines == 0:
        feedback.append("🚨 No experience or projects — this is an instant rejection for most recruiters. Add at least 2 projects.")
    elif proj_lines == 0:
        feedback.append("⚠️ No projects section — for students/juniors, projects are MORE important than experience.")

    # 5. Professional Polish — 20 pts
    polish = 0
    if email: polish += 5
    if len(skill_list) >= 3: polish += 5    # organized skills
    if bio and any(word in bio.lower() for word in ["experience", "passionate", "skilled", "driven", "expertise"]): polish += 5
    if target_role: polish += 5              # tailored resume
    factors["professional_polish"] = {"score": polish, "max": 20}
    score += polish
    if not target_role:
        feedback.append("💡 Resume is generic — tailoring it for a specific role increases selection chances by 40%.")

    score = min(100, score)

    # Time simulation
    if score >= 80:
        scan_time = "15-20 seconds (full read)"
        verdict = "✅ SHORTLISTED — Strong resume, recruiter would move forward"
    elif score >= 60:
        scan_time = "8-12 seconds (quick scan)"
        verdict = "🟡 MAYBE — Recruiter would put it in 'review later' pile"
    elif score >= 40:
        scan_time = "4-6 seconds (skim)"
        verdict = "🟠 WEAK — Recruiter would likely skip unless desperate"
    else:
        scan_time = "2-3 seconds (instant skip)"
        verdict = "❌ REJECTED — Resume doesn't make it past the 6-second test"

    # Positive feedback
    strengths = []
    if first_impression >= 12: strengths.append("Strong opening summary catches attention")
    if skill_score >= 20: strengths.append("Good keyword density for ATS systems")
    if work_score >= 20: strengths.append("Solid experience/project section")
    if polish >= 15: strengths.append("Professional formatting and polish")
    if cgpa >= 8.0: strengths.append("Strong academic record stands out")

    return {
        "selection_probability": score,
        "verdict": verdict,
        "estimated_scan_time": scan_time,
        "factors": factors,
        "strengths": strengths,
        "improvements": feedback,
        "recruiter_notes": f"For a {'targeted' if target_role else 'generic'} {target_role or 'technology'} role, this resume scores {score}/100.",
    }


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 12: Resume Personalization Engine
# ══════════════════════════════════════════════════════════════════════════════

COMPANY_PROFILES = {
    "google": {"culture": "Innovation-driven, data-focused", "values": ["Innovation", "Scalability", "Impact"], "keywords": ["distributed systems", "algorithms", "large-scale", "data structures", "innovation"], "tip": "Highlight algorithmic thinking and large-scale system experience"},
    "microsoft": {"culture": "Growth mindset, inclusive", "values": ["Empowerment", "Growth", "Inclusion"], "keywords": ["cloud", "enterprise", "Azure", "collaboration", "growth mindset"], "tip": "Show growth trajectory and collaborative project experience"},
    "amazon": {"culture": "Customer-obsessed, ownership", "values": ["Customer Obsession", "Ownership", "Bias for Action"], "keywords": ["customer-focused", "ownership", "metrics", "scalable", "efficiency"], "tip": "Frame everything in terms of customer impact and ownership"},
    "meta": {"culture": "Move fast, social impact", "values": ["Move Fast", "Be Bold", "Build Social Value"], "keywords": ["social platform", "mobile", "React", "community", "engagement"], "tip": "Highlight speed of delivery and user-facing feature experience"},
    "apple": {"culture": "Design excellence, privacy", "values": ["Design", "Privacy", "User Experience"], "keywords": ["design thinking", "user experience", "privacy", "quality", "attention to detail"], "tip": "Show attention to detail and design-focused thinking"},
    "startup": {"culture": "Fast-paced, wear many hats", "values": ["Adaptability", "Ownership", "Speed"], "keywords": ["full-stack", "MVP", "agile", "rapid prototyping", "ownership"], "tip": "Emphasize versatility and ability to ship quickly"},
}


def personalize_for_company(profile, company: str, role: str = "") -> Dict[str, Any]:
    """Tailor resume advice for a specific company/role."""
    company_lower = company.strip().lower()

    # Find matching company profile
    company_data = None
    matched_company = company
    for key, data in COMPANY_PROFILES.items():
        if key in company_lower or company_lower in key:
            company_data = data
            matched_company = key.title()
            break

    if not company_data:
        company_data = COMPANY_PROFILES["startup"]
        matched_company = company.strip().title()

    skills_list = [s.strip().lower() for s in (profile.skills or "").split(",") if s.strip()]

    # Check which company keywords the user has
    matching_keywords = [kw for kw in company_data["keywords"] if any(kw.lower() in s for s in skills_list)]
    missing_keywords = [kw for kw in company_data["keywords"] if not any(kw.lower() in s for s in skills_list)]

    # Generate personalized summary
    domain = profile.preferred_domain or "technology"
    skills_text = ", ".join([s.strip() for s in (profile.skills or "").split(",") if s.strip()][:4])

    tailored_summary = (
        f"Passionate {domain} professional with expertise in {skills_text}, "
        f"aligned with {matched_company}'s focus on {', '.join(company_data['values'][:2]).lower()}. "
        f"Eager to contribute to {matched_company}'s mission and drive impactful{' ' + role if role else ''} outcomes."
    )

    return {
        "company": matched_company,
        "company_culture": company_data["culture"],
        "company_values": company_data["values"],
        "tailored_summary": tailored_summary,
        "matching_keywords": matching_keywords,
        "missing_keywords": missing_keywords,
        "personalization_tip": company_data["tip"],
        "role": role or "General",
        "match_score": min(100, len(matching_keywords) * 25 + 25),
    }


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 13: Multi-Language Resume Support
# ══════════════════════════════════════════════════════════════════════════════

TAMIL_TRANSLATIONS = {
    "Professional Summary": "தொழிற்சாலைச் சுருக்கம்",
    "Education": "கல்வி",
    "Technical Skills": "தொழில்நுட்ப திறன்கள்",
    "Experience": "அனுபவம்",
    "Projects": "திட்டங்கள்",
    "Certifications": "சான்றிதழ்கள்",
    "Interests": "ஆர்வங்கள்",
    "Contact": "தொடர்புக்கு",
    "CGPA": "மதிப்பெண்",
}

SECTION_TRANSLATIONS = {
    "tamil": TAMIL_TRANSLATIONS,
    "english": {k: k for k in TAMIL_TRANSLATIONS},
}


def generate_multilang_resume(profile, language: str = "english", email: str = "") -> Dict[str, Any]:
    """Generate resume content in the specified language."""
    lang = language.lower().strip()
    translations = SECTION_TRANSLATIONS.get(lang, SECTION_TRANSLATIONS["english"])

    name = profile.full_name or "Your Name"
    skills = [s.strip() for s in (profile.skills or "").split(",") if s.strip()]

    sections = []

    # Summary
    if profile.bio:
        sections.append({
            "heading": translations.get("Professional Summary", "Professional Summary"),
            "content": profile.bio,
            "type": "text",
        })

    # Education
    sections.append({
        "heading": translations.get("Education", "Education"),
        "content": f"{profile.degree or 'Degree'} — {profile.university or 'University'}" + (f" ({translations.get('CGPA', 'CGPA')}: {profile.cgpa})" if profile.cgpa else ""),
        "type": "text",
    })

    # Skills
    if skills:
        sections.append({
            "heading": translations.get("Technical Skills", "Technical Skills"),
            "content": skills,
            "type": "tags",
        })

    # Interests
    interests = [s.strip() for s in (profile.interests or "").split(",") if s.strip()]
    if interests:
        sections.append({
            "heading": translations.get("Interests", "Interests"),
            "content": ", ".join(interests),
            "type": "text",
        })

    return {
        "language": lang,
        "language_label": "தமிழ்" if lang == "tamil" else "English",
        "name": name,
        "email": email,
        "sections": sections,
        "supported_languages": ["english", "tamil"],
    }


# ══════════════════════════════════════════════════════════════════════════════
# FEATURE 2: Role-Based Resume Customization 🔥
# ══════════════════════════════════════════════════════════════════════════════

ROLE_PROFILES = {
    "frontend developer": {
        "keywords": ["React", "JavaScript", "TypeScript", "HTML", "CSS", "Responsive Design", "UI/UX", "Accessibility", "Redux", "Performance"],
        "sections_order": ["summary", "skills", "projects", "experience", "education", "certifications"],
        "highlight_skills": {"react", "javascript", "typescript", "html", "css", "redux", "vue", "angular", "tailwind", "sass", "ui/ux"},
        "summary_style": "UI/UX-focused developer with expertise in modern frontend frameworks",
    },
    "backend developer": {
        "keywords": ["REST API", "Microservices", "Docker", "SQL", "Python", "Node.js", "PostgreSQL", "Redis", "Caching", "Security"],
        "sections_order": ["summary", "skills", "experience", "projects", "education", "certifications"],
        "highlight_skills": {"python", "java", "node.js", "sql", "docker", "rest api", "postgresql", "mongodb", "redis", "kafka"},
        "summary_style": "backend engineer skilled in scalable server-side architectures and API design",
    },
    "full stack developer": {
        "keywords": ["React", "Node.js", "SQL", "REST API", "Docker", "Git", "MongoDB", "TypeScript", "CI/CD", "Agile"],
        "sections_order": ["summary", "skills", "projects", "experience", "education", "certifications"],
        "highlight_skills": {"javascript", "react", "node.js", "sql", "html", "css", "docker", "typescript", "mongodb", "rest api"},
        "summary_style": "versatile full-stack developer comfortable across frontend and backend",
    },
    "data scientist": {
        "keywords": ["Python", "Machine Learning", "SQL", "Pandas", "TensorFlow", "Statistics", "Data Visualization", "A/B Testing", "Scikit-learn", "Jupyter"],
        "sections_order": ["summary", "skills", "projects", "experience", "education", "certifications"],
        "highlight_skills": {"python", "machine learning", "sql", "pandas", "numpy", "tensorflow", "pytorch", "data analysis", "scikit-learn", "r"},
        "summary_style": "data scientist with strong statistical and ML modeling skills",
    },
    "machine learning engineer": {
        "keywords": ["Python", "TensorFlow", "PyTorch", "MLOps", "Docker", "Kubernetes", "Deep Learning", "Model Deployment", "AWS", "CI/CD"],
        "sections_order": ["summary", "skills", "projects", "experience", "education", "certifications"],
        "highlight_skills": {"python", "tensorflow", "pytorch", "machine learning", "deep learning", "docker", "kubernetes", "aws", "mlops"},
        "summary_style": "ML engineer focused on deploying and scaling production ML systems",
    },
    "mobile developer": {
        "keywords": ["Flutter", "Dart", "React Native", "Android", "iOS", "Firebase", "REST API", "State Management", "App Publishing", "UI Design"],
        "sections_order": ["summary", "skills", "projects", "experience", "education", "certifications"],
        "highlight_skills": {"flutter", "dart", "react native", "android", "ios", "firebase", "kotlin", "swift"},
        "summary_style": "mobile developer experienced in building cross-platform applications",
    },
    "devops engineer": {
        "keywords": ["Docker", "Kubernetes", "AWS", "Terraform", "CI/CD", "Linux", "Jenkins", "Monitoring", "Infrastructure as Code", "Ansible"],
        "sections_order": ["summary", "skills", "experience", "certifications", "projects", "education"],
        "highlight_skills": {"docker", "kubernetes", "aws", "terraform", "ci/cd", "linux", "jenkins", "ansible", "git", "bash"},
        "summary_style": "DevOps engineer skilled in cloud infrastructure and deployment automation",
    },
    "cybersecurity analyst": {
        "keywords": ["Penetration Testing", "SIEM", "OWASP", "Network Security", "Incident Response", "Linux", "Compliance", "Vulnerability Assessment", "Forensics", "Python"],
        "sections_order": ["summary", "certifications", "skills", "experience", "projects", "education"],
        "highlight_skills": {"cybersecurity", "penetration testing", "linux", "network security", "python", "bash"},
        "summary_style": "security analyst focused on threat detection and vulnerability management",
    },
    "business analyst": {
        "keywords": ["SQL", "Excel", "Tableau", "Power BI", "Data Analysis", "Stakeholder Management", "Requirements Gathering", "Agile", "Communication", "Reporting"],
        "sections_order": ["summary", "experience", "skills", "education", "certifications", "projects"],
        "highlight_skills": {"sql", "excel", "tableau", "power bi", "data analysis", "communication"},
        "summary_style": "business analyst driving data-informed decisions and stakeholder alignment",
    },
    "management consultant": {
        "keywords": ["Strategy", "Financial Modeling", "Market Analysis", "PowerPoint", "Excel", "Communication", "Stakeholder", "ROI", "Case Analysis", "Leadership"],
        "sections_order": ["summary", "experience", "education", "leadership", "skills", "certifications"],
        "highlight_skills": {"excel", "financial modeling", "communication", "powerpoint", "data analysis", "sql", "tableau"},
        "summary_style": "strategy consultant with analytical rigor and client leadership experience",
    },
    "healthcare data analyst": {
        "keywords": ["Python", "Biostatistics", "SQL", "EHR", "HIPAA", "R", "Clinical Data", "Data Visualization", "Patient Outcomes", "Public Health"],
        "sections_order": ["summary", "experience", "skills", "education", "certifications", "research"],
        "highlight_skills": {"python", "sql", "r", "biostatistics", "data analysis", "ehr", "hipaa", "clinical data"},
        "summary_style": "healthcare data analyst improving patient outcomes through data-driven insights",
    },
    "software engineer": {
        "keywords": ["Python", "Java", "Data Structures", "Algorithms", "System Design", "Git", "Docker", "Testing", "Agile", "CI/CD"],
        "sections_order": ["summary", "skills", "experience", "projects", "education", "certifications"],
        "highlight_skills": {"python", "java", "c++", "git", "docker", "sql", "rest api", "data structures", "algorithms"},
        "summary_style": "software engineer with strong fundamentals in algorithms and system design",
    },
}


def customize_for_role(profile, target_role: str) -> Dict[str, Any]:
    """
    Customize resume for a specific target job role.
    Returns tailored keywords, section order, highlighted skills, and summary.
    """
    role_lower = target_role.strip().lower()

    # Find best match
    role_data = ROLE_PROFILES.get(role_lower)
    matched_role = target_role.strip()
    if not role_data:
        for key, val in ROLE_PROFILES.items():
            if role_lower in key or key in role_lower:
                role_data = val
                matched_role = key.title()
                break

    if not role_data:
        # Fallback to "software engineer"
        role_data = ROLE_PROFILES["software engineer"]
        matched_role = target_role.strip().title()

    # Student skills analysis
    student_skills = set()
    if profile:
        for field in [profile.skills, profile.resume_skills, profile.interests]:
            if field:
                for s in field.split(","):
                    student_skills.add(s.strip().lower())

    highlight = role_data["highlight_skills"]
    matching = sorted(student_skills & highlight)
    missing = sorted(highlight - student_skills)

    # Build tailored summary
    skills_text = ", ".join(matching[:4]) if matching else "relevant technologies"
    domain = profile.preferred_domain or "technology" if profile else "technology"
    tailored_summary = (
        f"Results-driven {role_data['summary_style']} with hands-on experience in {skills_text}. "
        f"Eager to apply strong technical fundamentals and project experience to deliver impact as a {matched_role}."
    )

    match_pct = round(len(matching) / max(1, len(highlight)) * 100)

    return {
        "target_role": matched_role,
        "tailored_keywords": role_data["keywords"],
        "sections_order": role_data["sections_order"],
        "matching_skills": matching,
        "skills_to_add": missing[:8],
        "tailored_summary": tailored_summary,
        "match_percentage": min(match_pct, 99),
        "tips": [
            f"Reorder your resume sections: {' → '.join(s.title() for s in role_data['sections_order'][:4])}",
            f"Add these keywords throughout: {', '.join(role_data['keywords'][:5])}",
            f"You match {len(matching)}/{len(highlight)} key skills — {'great fit!' if match_pct >= 60 else 'add the missing skills to improve'}",
            f"Tailor your summary to mention \"{matched_role}\" by name for ATS matching",
        ],
        "available_roles": sorted(k.title() for k in ROLE_PROFILES.keys()),
    }


# ══════════════════════════════════════════════════════════════════════════════
# FEATURE 6: Resume Upload Analyzer
# ══════════════════════════════════════════════════════════════════════════════

def analyze_uploaded_resume(
    resume_text: str,
    full_name: str = "",
    skills: str = "",
    preferred_domain: str = "",
) -> Dict[str, Any]:
    """
    Analyze uploaded resume text content.
    Scores content quality, identifies weak points, suggests improvements.
    """
    lines = [l.strip() for l in resume_text.split("\n") if l.strip()]
    total_lines = len(lines)
    word_count = len(resume_text.split())

    # ── Scoring dimensions ────────────────────────────────────────────────
    content_score = 0
    findings = []
    strengths = []

    # 1. Length check (15 pts)
    if word_count >= 300:
        content_score += 15
        strengths.append("Good resume length — detailed enough for recruiters")
    elif word_count >= 150:
        content_score += 10
        findings.append({"issue": "Resume is short", "suggestion": "Add more details to experience and projects sections", "severity": "medium"})
    elif word_count > 0:
        content_score += 5
        findings.append({"issue": "Resume is too brief", "suggestion": "Expand significantly — aim for at least 300 words", "severity": "high"})
    else:
        findings.append({"issue": "Resume appears empty", "suggestion": "Upload a resume with content to analyze", "severity": "critical"})

    # 2. Action verbs usage (15 pts)
    action_verbs_found = []
    for verb in ACTION_VERBS:
        if verb.lower() in resume_text.lower():
            action_verbs_found.append(verb)
    if len(action_verbs_found) >= 5:
        content_score += 15
        strengths.append(f"Strong use of action verbs: {', '.join(action_verbs_found[:5])}")
    elif len(action_verbs_found) >= 2:
        content_score += 8
        findings.append({"issue": "Limited action verbs", "suggestion": f"Use: {', '.join(ACTION_VERBS[:6])}", "severity": "medium"})
    else:
        content_score += 2
        findings.append({"issue": "No action verbs detected", "suggestion": "Start bullet points with verbs like: Developed, Designed, Implemented, Led", "severity": "high"})

    # 3. Metrics / quantification (15 pts)
    import re
    numbers = re.findall(r'\d+[%x]|\d+\s*(?:users|clients|projects|hours|months|years|team|members)', resume_text.lower())
    if len(numbers) >= 3:
        content_score += 15
        strengths.append("Good quantification — metrics make your achievements stand out")
    elif len(numbers) >= 1:
        content_score += 7
        findings.append({"issue": "Limited metrics/numbers", "suggestion": "Quantify achievements: 'Improved performance by X%', 'Served X+ users'", "severity": "medium"})
    else:
        content_score += 0
        findings.append({"issue": "No quantified achievements", "suggestion": "Add numbers everywhere: percentages, user counts, team sizes, time saved", "severity": "high"})

    # 4. Section coverage (20 pts)
    section_keywords = {
        "summary": ["summary", "objective", "about", "profile"],
        "education": ["education", "university", "degree", "college", "school"],
        "skills": ["skills", "technologies", "tools", "competencies", "tech stack"],
        "experience": ["experience", "work", "internship", "employment"],
        "projects": ["projects", "portfolio", "built", "developed"],
    }
    sections_found = []
    text_lower = resume_text.lower()
    for section, keywords in section_keywords.items():
        if any(kw in text_lower for kw in keywords):
            sections_found.append(section)

    section_score = min(20, len(sections_found) * 4)
    content_score += section_score
    missing_sections = [s for s in section_keywords if s not in sections_found]
    if missing_sections:
        findings.append({"issue": f"Missing sections: {', '.join(missing_sections)}", "suggestion": "Add these sections for a complete, ATS-friendly resume", "severity": "medium" if len(missing_sections) <= 2 else "high"})
    if len(sections_found) >= 4:
        strengths.append(f"Good section coverage: {', '.join(sections_found)}")

    # 5. Weak phrases detection (15 pts)
    weak_phrases = ["responsible for", "worked on", "helped with", "did a", "was involved", "good at", "used to"]
    weak_found = [wp for wp in weak_phrases if wp in text_lower]
    if not weak_found:
        content_score += 15
        strengths.append("No weak phrases detected — content sounds professional")
    elif len(weak_found) <= 2:
        content_score += 8
        findings.append({"issue": f"Weak phrases found: '{', '.join(weak_found)}'", "suggestion": "Replace with action-driven language. Use the Bullet Point Generator module!", "severity": "medium"})
    else:
        content_score += 3
        findings.append({"issue": f"Multiple weak phrases: '{', '.join(weak_found)}'", "suggestion": "Rewrite these using the Bullet Point Generator for professional versions", "severity": "high"})

    # 6. Contact info (10 pts)
    has_email = bool(re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', resume_text))
    has_phone = bool(re.search(r'[\+]?\d[\d\s\-]{7,}', resume_text))
    contact_score = 0
    if has_email: contact_score += 5
    if has_phone: contact_score += 5
    content_score += contact_score
    if not has_email:
        findings.append({"issue": "No email address found", "suggestion": "Include a professional email in resume header", "severity": "medium"})

    # 7. Skills density (10 pts)
    skill_list = [s.strip().lower() for s in (skills or "").split(",") if s.strip()]
    skills_in_resume = [s for s in skill_list if s in text_lower]
    if len(skills_in_resume) >= 5:
        content_score += 10
        strengths.append(f"Skills well-represented in resume content ({len(skills_in_resume)} found)")
    elif len(skills_in_resume) >= 2:
        content_score += 5
        findings.append({"issue": "Some profile skills not mentioned in resume", "suggestion": "Ensure all your key skills appear in the resume body, not just the skills section", "severity": "low"})
    elif skill_list:
        content_score += 2
        findings.append({"issue": "Profile skills barely present in resume text", "suggestion": "Weave your skills naturally into experience and project descriptions", "severity": "medium"})

    content_score = min(100, content_score)

    # Grade
    if content_score >= 80:
        grade = "Excellent"
    elif content_score >= 60:
        grade = "Good"
    elif content_score >= 40:
        grade = "Fair"
    else:
        grade = "Needs Work"

    return {
        "content_score": content_score,
        "grade": grade,
        "word_count": word_count,
        "line_count": total_lines,
        "sections_found": sections_found,
        "action_verbs_found": action_verbs_found[:8],
        "strengths": strengths,
        "findings": findings,
        "overall_summary": f"Your resume scores {content_score}/100 ({grade}). {'Great job!' if content_score >= 70 else 'There are improvements to make — see suggestions below.'}",
    }

