"""
AI Career Chatbot Engine — Emotion-Aware
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Rule-based career mentor chatbot that:
- Answers career questions using profile context
- Detects emotions (confusion, stress, frustration, excitement)
- Adjusts response tone based on detected emotion
- Suggests courses, skills, internships
- Provides resume tips, interview guidance, career advice
"""
from typing import Dict, Any, List, Optional
import random


# ── Emotion detection ────────────────────────────────────────────────────────
EMOTION_KEYWORDS = {
    "confused": ["confused", "don't know", "not sure", "can't decide", "which one", "help me choose", "no idea", "lost"],
    "stressed": ["stressed", "overwhelmed", "too much", "pressure", "anxious", "deadline", "can't cope", "burnout"],
    "frustrated": ["frustrated", "annoyed", "not working", "failed", "rejected", "give up", "tired of", "nothing works"],
    "excited": ["excited", "can't wait", "amazing", "love", "awesome", "great", "ready", "pumped"],
}

EMOTION_PREFIXES = {
    "confused": "I totally understand the confusion — it's normal when you have so many options! Let me help you think through this clearly. 🤝\n\n",
    "stressed": "I can sense you're under pressure, and that's completely valid. Take a breath — we'll tackle this step by step. 💙\n\n",
    "frustrated": "I hear your frustration, and I want you to know that setbacks are part of every successful career journey. Let's work through this together. 💪\n\n",
    "excited": "Love the energy! 🔥 Let's channel that excitement into action! \n\n",
}


def detect_emotion(message: str) -> str:
    """Detect emotion from message text."""
    msg = message.lower()
    best_emotion = "neutral"
    best_score = 0
    for emotion, keywords in EMOTION_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in msg)
        if score > best_score:
            best_score = score
            best_emotion = emotion
    return best_emotion


# ── Intent detection keywords ────────────────────────────────────────────────
INTENTS = {
    "career_advice": ["career", "path", "future", "what should i", "confused", "choose", "direction", "guide"],
    "resume_tips": ["resume", "cv", "ats", "improve resume", "resume tips", "resume help"],
    "skill_suggest": ["skill", "learn", "upskill", "what to learn", "technology", "programming"],
    "course_suggest": ["course", "tutorial", "certification", "training", "learn online"],
    "internship_help": ["internship", "apply", "job", "opportunity", "placement"],
    "interview_prep": ["interview", "prepare", "questions", "mock", "behavioral", "hr questions"],
    "project_ideas": ["project", "build", "portfolio", "side project", "practice"],
    "salary_info": ["salary", "pay", "compensation", "package", "ctc"],
    "motivation": ["motivation", "stuck", "give up", "stressed", "overwhelmed", "discouraged"],
    "greeting": ["hello", "hi", "hey", "good morning", "good evening", "howdy", "sup"],
}

# ── Response templates ───────────────────────────────────────────────────────

def _career_advice(profile) -> Dict[str, Any]:
    domain = profile.preferred_domain if profile else "technology"
    skills = (profile.skills or "").split(",") if profile else []
    skill_str = ", ".join(s.strip() for s in skills[:5]) if skills else "your current skills"

    responses = [
        f"Based on your interest in **{domain}** and skills in {skill_str}, here are my suggestions:\n\n"
        f"1. **Deep-dive into {domain}** — Focus on building 2-3 solid projects\n"
        f"2. **Fill skill gaps** — Check your Skill Gap Analysis tab for missing skills\n"
        f"3. **Apply strategically** — Target internships with 60%+ match scores\n"
        f"4. **Network actively** — Join communities and attend meetups in {domain}",

        f"Great question! With your background in {skill_str}, you're well-positioned for {domain}. "
        f"I recommend:\n\n"
        f"• Start with foundational projects to build your portfolio\n"
        f"• Take online certifications to validate your skills\n"
        f"• Apply to internships early — the best ones fill up fast\n"
        f"• Consider contributing to open-source projects in {domain}",
    ]
    suggestions = [
        "What skills should I learn next?",
        "Show me project ideas",
        "Help me prepare for interviews",
    ]
    return {"reply": random.choice(responses), "suggestions": suggestions}


def _resume_tips(profile) -> Dict[str, Any]:
    name = profile.full_name if profile else "there"
    responses = [
        f"Hey {name}! Here are top resume tips for tech roles:\n\n"
        "1. **Use action verbs** — Start bullets with Built, Developed, Designed, Implemented\n"
        "2. **Quantify impact** — \"Improved performance by 40%\" beats \"Made things faster\"\n"
        "3. **ATS keywords** — Include exact skills from the job description\n"
        "4. **Keep it concise** — 1 page for students, max 2 pages\n"
        "5. **Add projects** — They matter more than GPA for tech roles\n\n"
        "💡 Use our **Resume Builder** page to generate and score your resume!",
    ]
    suggestions = [
        "Generate my resume",
        "What's my ATS score?",
        "Show me career paths",
    ]
    return {"reply": random.choice(responses), "suggestions": suggestions}


def _skill_suggest(profile) -> Dict[str, Any]:
    domain = (profile.preferred_domain or "tech") if profile else "tech"
    domain_skills = {
        "Machine Learning": ["Python", "TensorFlow", "PyTorch", "Pandas", "NumPy", "Scikit-learn"],
        "Data Science": ["Python", "SQL", "Pandas", "Matplotlib", "Statistics", "Tableau"],
        "Software Development": ["Git", "Docker", "REST APIs", "System Design", "Testing"],
        "Frontend Development": ["React", "TypeScript", "CSS", "Tailwind", "Vite", "Next.js"],
        "Backend Development": ["Node.js", "Python", "PostgreSQL", "Redis", "Docker", "REST API"],
        "Full Stack Development": ["React", "Node.js", "SQL", "Docker", "Git", "TypeScript"],
        "Cybersecurity": ["Linux", "Networking", "Python", "Penetration Testing", "OWASP"],
        "Cloud Computing": ["AWS", "Docker", "Kubernetes", "Terraform", "CI/CD", "Linux"],
        "Mobile Development": ["Flutter", "React Native", "Firebase", "REST API", "Dart"],
    }

    skills = domain_skills.get(domain, ["Python", "Git", "SQL", "Docker", "REST APIs"])
    current_skills = set(s.strip().lower() for s in (profile.skills or "").split(",")) if profile else set()
    new_skills = [s for s in skills if s.lower() not in current_skills][:5]

    reply = f"For **{domain}**, here are the must-learn skills:\n\n"
    for i, s in enumerate(new_skills, 1):
        reply += f"{i}. **{s}** — High demand in industry\n"
    reply += "\n🎯 Check your **Skill Gap Analysis** tab for personalized recommendations!"

    suggestions = ["Recommend courses for these skills", "Show me a career roadmap", "What projects can I build?"]
    return {"reply": reply, "suggestions": suggestions}


def _course_suggest(profile) -> Dict[str, Any]:
    reply = ("Here are top platforms for free/affordable courses:\n\n"
             "📚 **Coursera** — University-backed courses with certificates\n"
             "🎓 **freeCodeCamp** — 100% free, project-based learning\n"
             "💻 **Kaggle Learn** — Quick, hands-on data science courses\n"
             "📖 **MIT OpenCourseWare** — Free MIT lectures\n"
             "🔬 **fast.ai** — Practical deep learning courses\n\n"
             "💡 Visit our **Courses** section for personalized recommendations based on your skill gaps!")
    suggestions = ["What skills should I learn?", "Show me project ideas", "Help with my resume"]
    return {"reply": reply, "suggestions": suggestions}


def _internship_help(profile) -> Dict[str, Any]:
    reply = ("Here's how to maximize your internship search:\n\n"
             "1. **Complete your profile** — Skills + resume = better AI matches\n"
             "2. **Check recommendations daily** — Our AI updates based on new listings\n"
             "3. **Apply early** — Don't wait for the deadline\n"
             "4. **Customize cover letters** — Mention specific projects relevant to the role\n"
             "5. **Follow up** — A polite follow-up email after 1 week shows initiative\n\n"
             "📊 Your **Dashboard** has AI-ranked internships tailored to your profile!")
    suggestions = ["How to write a cover letter?", "Prepare for interviews", "Improve my resume"]
    return {"reply": reply, "suggestions": suggestions}


def _interview_prep(profile) -> Dict[str, Any]:
    reply = ("Interview preparation tips:\n\n"
             "**Technical Interviews:**\n"
             "• Practice coding problems on LeetCode/HackerRank\n"
             "• Review data structures: Arrays, Trees, Graphs, Hash Maps\n"
             "• Know Big O complexity analysis\n\n"
             "**Behavioral Interviews:**\n"
             "• Use the STAR method (Situation, Task, Action, Result)\n"
             "• Prepare stories about teamwork, challenges, leadership\n\n"
             "**System Design (for senior roles):**\n"
             "• Study common patterns: Load balancing, Caching, Databases\n\n"
             "💡 Try our **Interview Prep AI** to practice with mock questions!")
    suggestions = ["Give me mock interview questions", "What's the STAR method?", "Project ideas for portfolio"]
    return {"reply": reply, "suggestions": suggestions}


def _project_ideas(profile) -> Dict[str, Any]:
    domain = (profile.preferred_domain or "tech") if profile else "tech"
    reply = (f"Here are project ideas for **{domain}**:\n\n"
             "🟢 **Beginner:** Personal portfolio website, Todo app, Weather dashboard\n"
             "🟡 **Intermediate:** Blog platform with auth, Chat app, E-commerce store\n"
             "🔴 **Advanced:** AI recommendation system, Real-time analytics dashboard, ML pipeline\n\n"
             "💡 Visit our **Project Ideas** page for AI-generated suggestions tailored to your skills!")
    suggestions = ["What skills do I need?", "Help with my resume", "Show career roadmap"]
    return {"reply": reply, "suggestions": suggestions}


def _salary_info(profile) -> Dict[str, Any]:
    reply = ("Here are typical internship stipends (varies by region):\n\n"
             "💰 **US:** $1,500–$8,000/month (top tech companies pay $6K+)\n"
             "💰 **India:** ₹10,000–₹80,000/month\n"
             "💰 **Europe:** €500–€3,000/month\n"
             "💰 **Remote:** Varies by company, often competitive\n\n"
             "📈 Full-time entry-level salaries are typically 2-4x internship pay.\n"
             "Focus on learning and experience — the compensation follows!")
    suggestions = ["How to negotiate salary?", "Internship tips", "Career path advice"]
    return {"reply": reply, "suggestions": suggestions}


def _motivation(profile) -> Dict[str, Any]:
    name = profile.full_name.split()[0] if profile and profile.full_name else "there"
    responses = [
        f"Hey {name}, I hear you. Tech career journeys are tough, but remember:\n\n"
        "💪 **Every expert was once a beginner**\n"
        "🎯 **Small daily progress beats big yearly goals**\n"
        "🌟 **You're already ahead by learning and applying**\n"
        "🚀 **Rejection is redirection** — keep applying\n\n"
        "Take it one skill, one project, one application at a time. You got this! 🔥",
    ]
    suggestions = ["Help me plan my career", "Give me project ideas", "What should I learn next?"]
    return {"reply": random.choice(responses), "suggestions": suggestions}


def _greeting(profile) -> Dict[str, Any]:
    name = profile.full_name.split()[0] if profile and profile.full_name else "there"
    reply = (f"Hey {name}! 👋 I'm your AI Career Assistant. I can help you with:\n\n"
             "🎯 **Career guidance** — Choose the right path\n"
             "📄 **Resume tips** — Build and improve your resume\n"
             "📚 **Course suggestions** — Find the best learning resources\n"
             "💼 **Internship advice** — Application strategies\n"
             "🎤 **Interview prep** — Practice questions and tips\n"
             "💡 **Project ideas** — Build your portfolio\n\n"
             "What would you like to explore today?")
    suggestions = ["Career advice", "Resume help", "What skills to learn?", "Interview prep"]
    return {"reply": reply, "suggestions": suggestions}


def _default_response(profile) -> Dict[str, Any]:
    reply = ("I'm still learning, but here are things I can help with:\n\n"
             "• Career path guidance\n"
             "• Resume tips and improvement\n"
             "• Skill and course suggestions\n"
             "• Internship application help\n"
             "• Interview preparation\n"
             "• Project ideas\n\n"
             "Try asking something like \"What career path should I choose?\" or \"Help me with my resume\"")
    suggestions = ["Career advice", "Resume help", "Skill suggestions", "Interview prep"]
    return {"reply": reply, "suggestions": suggestions}


# ── Main chatbot function ────────────────────────────────────────────────────

INTENT_HANDLERS = {
    "career_advice": _career_advice,
    "resume_tips": _resume_tips,
    "skill_suggest": _skill_suggest,
    "course_suggest": _course_suggest,
    "internship_help": _internship_help,
    "interview_prep": _interview_prep,
    "project_ideas": _project_ideas,
    "salary_info": _salary_info,
    "motivation": _motivation,
    "greeting": _greeting,
}


def detect_intent(message: str) -> str:
    """Detect the user's intent from the message text."""
    msg = message.lower().strip()
    best_intent = "unknown"
    best_score = 0

    for intent, keywords in INTENTS.items():
        score = sum(1 for kw in keywords if kw in msg)
        if score > best_score:
            best_score = score
            best_intent = intent

    return best_intent


def generate_chatbot_response(message: str, profile=None) -> Dict[str, Any]:
    """
    Generate an emotion-aware chatbot response.
    Uses profile context for personalized responses.
    Detects emotion and adjusts tone accordingly.

    Returns: {"reply": str, "suggestions": [str], "emotion": str}
    """
    intent = detect_intent(message)
    emotion = detect_emotion(message)
    handler = INTENT_HANDLERS.get(intent, _default_response)
    result = handler(profile)

    # Prepend emotion-aware prefix if emotion detected
    prefix = EMOTION_PREFIXES.get(emotion, "")
    if prefix:
        result["reply"] = prefix + result["reply"]
    result["emotion"] = emotion

    return result
