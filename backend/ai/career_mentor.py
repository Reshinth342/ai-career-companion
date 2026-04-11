"""
AI Career Mentor Engine — claude3.md Implementation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
A highly personalised AI Career Mentor that acts as
mentor + coach + strategist.

Core capabilities:
  1. Career Guidance
  2. Resume Improvement
  3. Skill Recommendation
  4. Course Suggestion
  5. Internship / Job Help
  6. Roadmap Generation
  7. Motivation + Reality Check

All responses follow the structured format:
  1. Insight  →  short explanation
  2. Steps    →  actionable next steps
  3. Bonus Tip (optional)
"""
from typing import Dict, Any, List, Optional
import random


# ═══════════════════════════════════════════════════════════════════════════════
#  Profile context builder
# ═══════════════════════════════════════════════════════════════════════════════

def _build_context(profile) -> Dict[str, Any]:
    """Extract useful context from profile for personalisation."""
    if not profile:
        return {
            "name": "there",
            "skills": [],
            "domain": "technology",
            "education": "",
            "degree": "",
            "cgpa": 0.0,
            "interests": [],
            "resume_skills": [],
            "has_resume": False,
        }
    return {
        "name": (profile.full_name or "").split()[0] if profile.full_name else "there",
        "skills": [s.strip() for s in (profile.skills or "").split(",") if s.strip()],
        "domain": profile.preferred_domain or "technology",
        "education": profile.university or "",
        "degree": profile.degree or "",
        "cgpa": profile.cgpa or 0.0,
        "interests": [i.strip() for i in (profile.interests or "").split(",") if i.strip()],
        "resume_skills": [s.strip() for s in (profile.resume_skills or "").split(",") if s.strip()],
        "has_resume": bool(profile.resume_path),
    }


# ═══════════════════════════════════════════════════════════════════════════════
#  Category detection
# ═══════════════════════════════════════════════════════════════════════════════

CATEGORY_KEYWORDS = {
    "career": [
        "career", "path", "future", "confused", "what should i do", "direction",
        "choose", "guide", "after", "which field", "right path", "don't know",
        "what to do", "options", "switch", "transition",
    ],
    "resume": [
        "resume", "cv", "ats", "improve resume", "rewrite", "project section",
        "experience section", "summary", "objective", "format", "template",
    ],
    "skill": [
        "skill", "learn", "upskill", "missing", "gap", "what to learn",
        "technology", "programming", "framework", "tool", "improve",
    ],
    "course": [
        "course", "tutorial", "certification", "training", "learn online",
        "platform", "udemy", "coursera", "mooc", "class", "workshop",
    ],
    "internship": [
        "internship", "apply", "job", "opportunity", "placement", "role",
        "company", "hiring", "position", "application", "offer",
    ],
    "roadmap": [
        "roadmap", "plan", "what next", "step by step", "timeline",
        "next step", "how to start", "begin", "journey", "milestone",
    ],
    "motivation": [
        "motivation", "stuck", "give up", "overwhelmed", "discouraged",
        "stressed", "anxious", "failed", "rejected", "depressed", "tired",
        "frustrated", "hopeless", "scared",
    ],
}


def detect_category(message: str, explicit_category: Optional[str] = None) -> str:
    """Detect user query category from message text or use explicit if given."""
    if explicit_category and explicit_category in CATEGORY_KEYWORDS:
        return explicit_category

    msg = message.lower().strip()
    best, best_score = "career", 0
    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in msg)
        if score > best_score:
            best_score = score
            best = category
    return best


# ═══════════════════════════════════════════════════════════════════════════════
#  Domain-specific knowledge base
# ═══════════════════════════════════════════════════════════════════════════════

DOMAIN_SKILLS = {
    "Machine Learning": ["Python", "TensorFlow", "PyTorch", "Pandas", "NumPy", "Scikit-learn", "Math/Statistics"],
    "Data Science": ["Python", "SQL", "Pandas", "Matplotlib", "Statistics", "Tableau", "Power BI"],
    "Software Development": ["Git", "Docker", "REST APIs", "System Design", "Testing", "CI/CD"],
    "Frontend Development": ["React", "TypeScript", "CSS", "Tailwind CSS", "Vite", "Next.js", "Figma"],
    "Backend Development": ["Node.js", "Python", "PostgreSQL", "Redis", "Docker", "REST API", "GraphQL"],
    "Full Stack Development": ["React", "Node.js", "SQL", "Docker", "Git", "TypeScript", "MongoDB"],
    "Cybersecurity": ["Linux", "Networking", "Python", "Penetration Testing", "OWASP", "Wireshark"],
    "Cloud Computing": ["AWS", "Docker", "Kubernetes", "Terraform", "CI/CD", "Linux", "Ansible"],
    "Mobile Development": ["Flutter", "React Native", "Firebase", "REST API", "Dart", "Swift/Kotlin"],
    "DevOps": ["Docker", "Kubernetes", "Jenkins", "Terraform", "AWS", "Linux", "Git", "CI/CD"],
    "AI/NLP": ["Python", "Transformers", "Hugging Face", "spaCy", "NLTK", "PyTorch", "LangChain"],
    "Game Development": ["Unity", "C#", "Unreal Engine", "C++", "3D Math", "Blender"],
    "Blockchain": ["Solidity", "Ethereum", "Web3.js", "Smart Contracts", "Cryptography"],
    "UI/UX Design": ["Figma", "Adobe XD", "Wireframing", "User Research", "Prototyping", "CSS"],
    "Agriculture Technology": ["GIS", "IoT", "Data Analysis", "Python", "Remote Sensing", "Drone Tech"],
}

DOMAIN_CAREER_PATHS = {
    "Machine Learning": [
        {"career": "ML Engineer", "why": "Your programming + math background is a direct match", "next": "Build 2-3 ML projects with real datasets"},
        {"career": "AI Researcher", "why": "Strong foundation in algorithms and model architectures", "next": "Publish a paper or contribute to open-source ML"},
        {"career": "Data Engineer", "why": "ML skills transfer well to building data pipelines", "next": "Learn Apache Spark and cloud data services"},
    ],
    "Data Science": [
        {"career": "Data Analyst", "why": "SQL + visualization skills are in high demand", "next": "Build a portfolio of interactive dashboards"},
        {"career": "Business Intelligence Analyst", "why": "Data skills combined with business insight", "next": "Learn Tableau/Power BI and domain knowledge"},
        {"career": "Data Scientist", "why": "Statistical modeling + programming is a powerful combo", "next": "Complete end-to-end data science projects"},
    ],
    "Software Development": [
        {"career": "Software Engineer", "why": "Core CS skills are universally valuable", "next": "Master DSA and system design patterns"},
        {"career": "DevOps Engineer", "why": "Development + operations experience is highly sought", "next": "Get AWS/GCP certified and learn Kubernetes"},
        {"career": "Solutions Architect", "why": "Strong system design thinking", "next": "Study cloud architectures and get certified"},
    ],
}

COURSE_RECOMMENDATIONS = {
    "Machine Learning": [
        {"title": "Machine Learning by Andrew Ng", "platform": "Coursera", "level": "Beginner", "time": "11 weeks"},
        {"title": "Deep Learning Specialization", "platform": "Coursera", "level": "Intermediate", "time": "4 months"},
        {"title": "Practical Deep Learning", "platform": "fast.ai", "level": "Intermediate", "time": "7 weeks"},
    ],
    "Data Science": [
        {"title": "IBM Data Science Professional Certificate", "platform": "Coursera", "level": "Beginner", "time": "10 months"},
        {"title": "Python for Data Science", "platform": "Kaggle Learn", "level": "Beginner", "time": "2 weeks"},
        {"title": "Statistics & Probability", "platform": "Khan Academy", "level": "Beginner", "time": "Self-paced"},
    ],
    "Software Development": [
        {"title": "CS50: Introduction to Computer Science", "platform": "edX (Harvard)", "level": "Beginner", "time": "12 weeks"},
        {"title": "The Odin Project", "platform": "Free / Self-paced", "level": "Beginner", "time": "6 months"},
        {"title": "System Design Interview Prep", "platform": "Educative.io", "level": "Intermediate", "time": "4 weeks"},
    ],
    "Frontend Development": [
        {"title": "The Complete JavaScript Course", "platform": "Udemy", "level": "Beginner", "time": "69 hours"},
        {"title": "React — The Complete Guide", "platform": "Udemy", "level": "Intermediate", "time": "48 hours"},
        {"title": "CSS for JavaScript Developers", "platform": "Josh Comeau", "level": "Intermediate", "time": "Self-paced"},
    ],
    "Backend Development": [
        {"title": "Node.js — The Complete Guide", "platform": "Udemy", "level": "Beginner", "time": "40 hours"},
        {"title": "Designing Data-Intensive Applications", "platform": "Book", "level": "Intermediate", "time": "Self-paced"},
        {"title": "PostgreSQL Bootcamp", "platform": "Udemy", "level": "Beginner", "time": "20 hours"},
    ],
}


# ═══════════════════════════════════════════════════════════════════════════════
#  Response generators — one per capability
# ═══════════════════════════════════════════════════════════════════════════════

def _career_guidance(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 1: Career Guidance — suggest 2-3 suitable paths."""
    domain = ctx["domain"]
    skills_str = ", ".join(ctx["skills"][:5]) if ctx["skills"] else "your current skills"
    degree = ctx["degree"] or "your degree"

    paths = DOMAIN_CAREER_PATHS.get(domain, [
        {"career": f"{domain} Specialist", "why": f"Your interest in {domain} aligns with industry demand", "next": "Build 2-3 portfolio projects"},
        {"career": "Technical Consultant", "why": "Strong analytical skills can lead to consulting", "next": "Get domain certifications and network actively"},
        {"career": "Product Manager", "why": "Technical background + domain knowledge is ideal for PM roles", "next": "Learn product management frameworks (Agile, Scrum)"},
    ])

    steps_list = []
    for i, p in enumerate(paths[:3], 1):
        steps_list.append({
            "step_number": i,
            "action": f"Consider: {p['career']}",
            "detail": f"{p['why']}. **Next:** {p['next']}",
        })

    # Reality check
    gap_skills = _get_skill_gaps(ctx)
    reality = ""
    if gap_skills:
        reality = f" Be aware that you currently lack: {', '.join(gap_skills[:3])}. Filling these gaps will be essential."

    return {
        "insight": f"With your background in **{degree}** and skills in {skills_str}, you have solid options in the **{domain}** space.{reality}",
        "steps": steps_list,
        "bonus_tip": f"Join online communities and attend meetups in {domain} — networking often leads to hidden opportunities!",
        "category": "career",
        "suggestions": ["What skills should I learn?", "Show me a roadmap", "Help with my resume"],
    }


def _resume_improvement(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 2: Resume Improvement."""
    name = ctx["name"]
    has_resume = ctx["has_resume"]

    steps = [
        {"step_number": 1, "action": "Use strong action verbs", "detail": "Start each bullet with **Built**, **Developed**, **Designed**, **Implemented**, **Optimized** — not 'Worked on' or 'Helped with'"},
        {"step_number": 2, "action": "Quantify your impact", "detail": "Instead of 'Improved performance', write '**Improved page load speed by 40%**' — numbers make recruiters stop and read"},
        {"step_number": 3, "action": "Add ATS-friendly keywords", "detail": "Mirror exact skills and technologies from the job description. ATS systems scan for keyword matches"},
        {"step_number": 4, "action": "Optimize structure", "detail": "Keep to **1 page** (students/juniors). Order: Contact → Summary → Skills → Projects → Education → Certifications"},
    ]

    if not has_resume:
        steps.append({"step_number": 5, "action": "Upload your resume", "detail": "Visit our **Resume Builder** page to generate and score your resume with AI-powered ATS analysis"})

    insight = f"Hey {name}! A strong resume is your first impression — most recruiters spend only **6-7 seconds** scanning it. Let's make every second count."
    if "project" in message.lower():
        insight = f"Hey {name}! Your **Projects section** is the most important part for students. Recruiters want to see what you can build, not just what you studied."

    return {
        "insight": insight,
        "steps": steps,
        "bonus_tip": "Use our **Resume Builder** to generate an ATS-optimized resume and get an instant score!",
        "category": "resume",
        "suggestions": ["Generate my resume", "What's my ATS score?", "Career guidance"],
    }


def _skill_recommendation(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 3: Skill Recommendation — identify missing + prioritize."""
    domain = ctx["domain"]
    current = set(s.lower() for s in ctx["skills"])
    required = DOMAIN_SKILLS.get(domain, ["Python", "Git", "SQL", "Docker", "REST APIs", "Linux"])
    missing = [s for s in required if s.lower() not in current]
    have = [s for s in required if s.lower() in current]

    steps = []
    for i, skill in enumerate(missing[:5], 1):
        priority = "🔴 High" if i <= 2 else ("🟡 Medium" if i <= 4 else "🟢 Nice-to-have")
        steps.append({
            "step_number": i,
            "action": f"Learn **{skill}** ({priority} priority)",
            "detail": f"Essential for {domain} roles. Start with free tutorials and build a small project using {skill}",
        })

    if not missing:
        steps = [{"step_number": 1, "action": "You're well-equipped!", "detail": f"You already have strong coverage of {domain} skills. Focus on deepening expertise and building advanced projects."}]

    readiness = int(len(have) / max(len(required), 1) * 100)
    gap_note = f" You're at **{readiness}% readiness** for {domain} roles." if missing else ""

    return {
        "insight": f"For **{domain}**, the industry expects these core skills: {', '.join(required[:6])}.{gap_note}",
        "steps": steps,
        "bonus_tip": f"Check your **Skill Gap Analysis** tab on the dashboard for a personalised breakdown!",
        "category": "skill",
        "suggestions": ["Recommend courses", "Show me a roadmap", "What projects can I build?"],
    }


def _course_suggestion(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 4: Course Suggestion with levels + time."""
    domain = ctx["domain"]
    courses = COURSE_RECOMMENDATIONS.get(domain, [
        {"title": "CS50 by Harvard", "platform": "edX", "level": "Beginner", "time": "12 weeks"},
        {"title": "freeCodeCamp Full Curriculum", "platform": "freeCodeCamp", "level": "Beginner", "time": "6 months"},
        {"title": "The Odin Project", "platform": "Free", "level": "Beginner", "time": "6 months"},
    ])

    steps = []
    for i, c in enumerate(courses[:4], 1):
        steps.append({
            "step_number": i,
            "action": f"**{c['title']}** — {c['platform']}",
            "detail": f"📊 Level: {c['level']} | ⏱️ Duration: {c['time']}",
        })

    return {
        "insight": f"Here are the top recommended courses for **{domain}**. I've ordered them by learning progression — start from the top!",
        "steps": steps,
        "bonus_tip": "Most platforms offer free trials or audit options. Start with a free course to test your interest before committing!",
        "category": "course",
        "suggestions": ["What skills am I missing?", "Career guidance", "Help with my resume"],
    }


def _internship_help(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 5: Internship / Job Help."""
    domain = ctx["domain"]
    skills_str = ", ".join(ctx["skills"][:4]) if ctx["skills"] else "your skills"

    role_suggestions = {
        "Machine Learning": ["ML Engineering Intern", "Data Science Intern", "AI Research Assistant"],
        "Data Science": ["Data Analyst Intern", "Business Intelligence Intern", "Analytics Intern"],
        "Software Development": ["Software Engineering Intern", "Backend Developer Intern", "QA Intern"],
        "Frontend Development": ["Frontend Developer Intern", "UI Developer Intern", "Web Design Intern"],
        "Backend Development": ["Backend Developer Intern", "API Developer Intern", "DevOps Intern"],
    }
    roles = role_suggestions.get(domain, [f"{domain} Intern", "Technical Intern", "Research Intern"])

    steps = [
        {"step_number": 1, "action": f"Target these roles: {', '.join(roles[:3])}", "detail": f"Based on your skills in {skills_str}, these roles are the best match for your profile"},
        {"step_number": 2, "action": "Complete your profile & upload resume", "detail": "Profiles with complete information and a resume get **3x more matches** from our AI"},
        {"step_number": 3, "action": "Apply early and strategically", "detail": "Don't wait for deadlines. Apply to 5-10 internships per week and customise each cover letter"},
        {"step_number": 4, "action": "Prepare for interviews", "detail": "Practice coding problems on LeetCode and prepare STAR stories for behavioral rounds"},
    ]

    return {
        "insight": f"With your background in **{domain}**, you're a strong candidate for several internship roles. The key is strategic application — quality over quantity.",
        "steps": steps,
        "bonus_tip": "Check the **Dashboard** for AI-ranked internships tailored to your profile — apply to those with 60%+ match score first!",
        "category": "internship",
        "suggestions": ["How to write a cover letter?", "Interview preparation", "Improve my resume"],
    }


def _roadmap_generation(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 6: Roadmap Generation — step-by-step plan."""
    domain = ctx["domain"]
    current_skills = ctx["skills"]
    gap_skills = _get_skill_gaps(ctx)

    phase_1_skills = gap_skills[:3] if gap_skills else ["Advanced " + domain + " concepts"]
    phase_2_projects = {
        "Machine Learning": "Build an ML model that solves a real problem (e.g., predict house prices, classify images)",
        "Data Science": "Create an end-to-end data analysis project with visualization dashboard",
        "Software Development": "Build a full-stack web application with authentication and database",
        "Frontend Development": "Build a responsive portfolio website and a React SPA with API integration",
        "Backend Development": "Build a REST API with authentication, database, and deployment",
    }

    steps = [
        {
            "step_number": 1,
            "action": "Step 1 → Learn the basics",
            "detail": f"Focus on: {', '.join(phase_1_skills)}. Use free resources like freeCodeCamp, Kaggle Learn, or YouTube tutorials. **Timeline: 4-6 weeks**",
        },
        {
            "step_number": 2,
            "action": "Step 2 → Build real projects",
            "detail": phase_2_projects.get(domain, f"Build 2-3 projects in {domain} to demonstrate your skills") + ". **Timeline: 6-8 weeks**",
        },
        {
            "step_number": 3,
            "action": "Step 3 → Get certified",
            "detail": f"Earn a relevant certification in {domain}. This validates your skills to employers. **Timeline: 2-4 weeks**",
        },
        {
            "step_number": 4,
            "action": "Step 4 → Apply for internships",
            "detail": "Start applying! Tailor your resume for each role, prepare for interviews, and leverage your portfolio. **Timeline: Ongoing**",
        },
    ]

    total_time = "3-5 months"
    if len(gap_skills) > 4:
        total_time = "5-7 months"
    elif len(gap_skills) <= 1:
        total_time = "2-3 months"

    readiness = max(0, 100 - len(gap_skills) * 15)

    return {
        "insight": f"Here's your personalised roadmap for **{domain}**. You're currently at **{readiness}% readiness**. Estimated time to job-ready: **{total_time}**.",
        "steps": steps,
        "bonus_tip": "Visit the **Roadmap** page for a detailed, visual career roadmap with resources for each phase!",
        "category": "roadmap",
        "suggestions": ["What skills am I missing?", "Recommend courses", "Show internships"],
    }


def _motivation_reality(ctx: Dict[str, Any], message: str) -> Dict[str, Any]:
    """Capability 7: Motivation + Reality Check."""
    name = ctx["name"]
    skills_count = len(ctx["skills"])
    has_resume = ctx["has_resume"]

    # Encouragement
    strengths = []
    if skills_count >= 3:
        strengths.append(f"you already have **{skills_count} skills** on your profile")
    if has_resume:
        strengths.append("you have a resume uploaded and ready")
    if ctx["education"]:
        strengths.append(f"your education at **{ctx['education']}** is a solid foundation")

    strength_line = ""
    if strengths:
        strength_line = " Remember: " + ", ".join(strengths) + ". You're further ahead than you think!"

    # Reality check (honest gaps)
    gaps = []
    if skills_count < 3:
        gaps.append("Add more skills to your profile — aim for at least 5 relevant skills")
    if not has_resume:
        gaps.append("Upload or build your resume — it's essential for applications")
    gap_skills = _get_skill_gaps(ctx)
    if gap_skills:
        gaps.append(f"You're missing key skills: {', '.join(gap_skills[:3])}")

    steps = [
        {"step_number": 1, "action": "Acknowledge your progress", "detail": f"Every expert was once a beginner.{strength_line}"},
        {"step_number": 2, "action": "Focus on one thing at a time", "detail": "Don't try to learn everything at once. Pick ONE skill or project and commit to it for 2 weeks."},
        {"step_number": 3, "action": "Set a small daily goal", "detail": "30 minutes of coding, 1 LeetCode problem, or reading 1 article. Small daily progress beats big yearly goals."},
    ]

    if gaps:
        steps.append({
            "step_number": 4,
            "action": "Honest reality check",
            "detail": "Here's what to work on: " + "; ".join(gaps) + ". Addressing these will significantly boost your profile.",
        })

    return {
        "insight": f"Hey {name}, I hear you. Career journeys are tough, and it's completely normal to feel this way. But let me give you both encouragement AND honest feedback. 💪",
        "steps": steps,
        "bonus_tip": "Rejection is redirection — every 'no' brings you closer to the right 'yes'. Keep applying! 🚀",
        "category": "motivation",
        "suggestions": ["Help me plan my career", "What should I learn next?", "Project ideas"],
    }


# ═══════════════════════════════════════════════════════════════════════════════
#  Helpers
# ═══════════════════════════════════════════════════════════════════════════════

def _get_skill_gaps(ctx: Dict[str, Any]) -> List[str]:
    """Return skills the user is missing for their domain."""
    domain = ctx["domain"]
    current = set(s.lower() for s in ctx["skills"])
    required = DOMAIN_SKILLS.get(domain, [])
    return [s for s in required if s.lower() not in current]


# ═══════════════════════════════════════════════════════════════════════════════
#  Category → handler mapping
# ═══════════════════════════════════════════════════════════════════════════════

CATEGORY_HANDLERS = {
    "career": _career_guidance,
    "resume": _resume_improvement,
    "skill": _skill_recommendation,
    "course": _course_suggestion,
    "internship": _internship_help,
    "roadmap": _roadmap_generation,
    "motivation": _motivation_reality,
}


# ═══════════════════════════════════════════════════════════════════════════════
#  Main entry point
# ═══════════════════════════════════════════════════════════════════════════════

def generate_mentor_response(
    message: str,
    profile=None,
    category: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate a structured mentor response.

    Returns:
        {
            "insight": str,
            "steps": [{"step_number": int, "action": str, "detail": str}, ...],
            "bonus_tip": str,
            "category": str,
            "suggestions": [str, ...]
        }
    """
    ctx = _build_context(profile)
    detected_cat = detect_category(message, category)
    handler = CATEGORY_HANDLERS.get(detected_cat, _career_guidance)
    result = handler(ctx, message)
    return result
