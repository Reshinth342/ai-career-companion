"""
Course Recommendation Engine
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Suggests courses based on skill gaps, career goals, and interests.
Returns courses with links, difficulty, duration, and ratings.
"""
from typing import List, Dict, Any


# ── Course catalog mapped to skills ──────────────────────────────────────────
COURSE_CATALOG = {
    "python": [
        {"title": "Python for Everybody Specialization", "url": "https://www.coursera.org/specializations/python", "platform": "Coursera", "difficulty": "beginner", "duration": "3 months", "rating": 4.8, "skills": ["Python", "Programming", "Data Structures"]},
        {"title": "Automate the Boring Stuff with Python", "url": "https://www.udemy.com/course/automate/", "platform": "Udemy", "difficulty": "beginner", "duration": "10 hours", "rating": 4.7, "skills": ["Python", "Automation", "Scripting"]},
        {"title": "Introduction to Python Programming", "url": "https://bit.ly/edx-python", "platform": "edX", "difficulty": "beginner", "duration": "4 weeks", "rating": 4.6, "skills": ["Python", "Programming"]},
    ],
    "machine learning": [
        {"title": "Machine Learning Specialization", "url": "https://www.coursera.org/specializations/machine-learning-introduction", "platform": "Coursera", "difficulty": "intermediate", "duration": "12 weeks", "rating": 4.9, "skills": ["Machine Learning", "Scikit-learn", "Python"]},
        {"title": "Machine Learning A-Z", "url": "https://www.udemy.com/course/machinelearning/", "platform": "Udemy", "difficulty": "intermediate", "duration": "40 hours", "rating": 4.5, "skills": ["Machine Learning", "Algorithms"]},
        {"title": "Google Data Analytics Certificate", "url": "https://www.coursera.org/professional-certificates/google-data-analytics", "platform": "Google Career Certificates", "difficulty": "beginner", "duration": "6 months", "rating": 4.8, "skills": ["Data Analysis", "SQL", "R"]},
    ],
    "cloud": [
        {"title": "AWS Cloud Practitioner Essentials", "url": "https://explore.skillbuilder.aws/learn/course/external/view/elearning/134/aws-cloud-practitioner-essentials", "platform": "AWS Training", "difficulty": "beginner", "duration": "6 hours", "rating": 4.7, "skills": ["Cloud Computing", "AWS"]},
        {"title": "Microsoft Azure Fundamentals", "url": "https://learn.microsoft.com/en-us/training/paths/az-900-fundamentals-it-practitioners/", "platform": "Microsoft Learn", "difficulty": "beginner", "duration": "8 hours", "rating": 4.8, "skills": ["Cloud Computing", "Azure"]},
    ],
    "web development": [
        {"title": "Responsive Web Design", "url": "https://www.freecodecamp.org/learn/2022/responsive-web-design/", "platform": "freeCodeCamp", "difficulty": "beginner", "duration": "300 hours", "rating": 4.9, "skills": ["HTML", "CSS"]},
        {"title": "Postman API Fundamentals", "url": "https://academy.postman.com/api-fundamentals", "platform": "LinkedIn Learning", "difficulty": "beginner", "duration": "2 hours", "rating": 4.6, "skills": ["API", "Postman"]},
    ],
    "biochemistry": [
       {"title": "Molecular Biology", "url": "https://www.edx.org/course/molecular-biology", "platform": "edX", "difficulty": "intermediate", "duration": "8 weeks", "rating": 4.7, "skills": ["Biochemistry", "Molecular Biology"]},
    ],
    "design": [
        {"title": "Graphic Design Specialization", "url": "https://www.coursera.org/specializations/graphic-design", "platform": "Coursera", "difficulty": "beginner", "duration": "6 months", "rating": 4.8, "skills": ["Design", "Adobe"]},
        {"title": "UI/UX Design Specialization", "url": "https://www.coursera.org/specializations/ui-ux-design", "platform": "Coursera", "difficulty": "beginner", "duration": "4 months", "rating": 4.7, "skills": ["UI/UX", "Figma"]},
        {"title": "Adobe Illustrator CC", "url": "https://www.skillshare.com/classes/Adobe-Illustrator-CC-Essentials-Training-Course/1857904033", "platform": "Skillshare", "difficulty": "beginner", "duration": "5 hours", "rating": 4.9, "skills": ["Design", "Illustrator"]},
    ],
    "business": [
        {"title": "Digital Marketing Specialization", "url": "https://www.coursera.org/specializations/digital-marketing", "platform": "Coursera", "difficulty": "beginner", "duration": "8 months", "rating": 4.8, "skills": ["Marketing", "Business"]},
        {"title": "Introduction to Finance", "url": "https://www.futurelearn.com/courses/introduction-to-finance", "platform": "FutureLearn", "difficulty": "beginner", "duration": "3 weeks", "rating": 4.6, "skills": ["Finance", "Business"]},
        {"title": "Data Science for Business", "url": "https://www.greatlearning.in/academy/learn-for-free/courses/data-science-for-business", "platform": "Great Learning", "difficulty": "beginner", "duration": "2 hours", "rating": 4.5, "skills": ["Data Science", "Business"]},
    ]
}

# ── Fallback ────────────────────────────────────────────────────────────────
GENERIC_COURSES = [
    {"title": "Excel Skills for Business", "url": "https://www.coursera.org/specializations/excel", "platform": "Coursera", "difficulty": "beginner", "duration": "6 weeks", "rating": 4.8, "skills": ["Excel", "Business"]},
    {"title": "English for Career Development", "url": "https://www.coursera.org/learn/careerdevelopment", "platform": "Coursera", "difficulty": "beginner", "duration": "4 weeks", "rating": 4.7, "skills": ["Communication", "Career"]},
    {"title": "Intro to Computer Science", "url": "https://www.khancademy.org/computing/computer-science", "platform": "Khan Academy", "difficulty": "beginner", "duration": "Self-paced", "rating": 4.9, "skills": ["CS", "Programming"]},
    {"title": "Introduction to AI", "url": "https://www.udacity.com/course/intro-to-artificial-intelligence--cs271", "platform": "Udacity", "difficulty": "intermediate", "duration": "4 months", "rating": 4.6, "skills": ["AI", "Machine Learning"]},
    {"title": "Data Management in Agriculture", "url": "https://www.simplilearn.com/big-data-course-training", "platform": "Simplilearn", "difficulty": "beginner", "duration": "8 hours", "rating": 4.5, "skills": ["Data", "Agriculture"]},
     {"title": "Intro to SQL", "url": "https://www.datacamp.com/courses/introduction-to-sql", "platform": "DataCamp", "difficulty": "beginner", "duration": "4 hours", "rating": 4.8, "skills": ["SQL", "Databases"]},
     {"title": "React for Beginners", "url": "https://pluralsight.com/courses/react-js-getting-started", "platform": "Pluralsight", "difficulty": "beginner", "duration": "5 hours", "rating": 4.7, "skills": ["React", "JavaScript"]}
]


def recommend_courses(profile, gap_skills: list = None) -> Dict[str, Any]:
    """
    Recommend courses based on skill gaps, career goals, and interests.
    """
    target_skills = []
    
    # 1. Use gap skills if provided
    if gap_skills:
        for s in gap_skills:
            if isinstance(s, dict):
                target_skills.append(s.get("skill", "").lower())
            else:
                target_skills.append(str(s).lower())

    # 2. Use preferred domain
    if profile and profile.preferred_domain:
        target_skills.append(profile.preferred_domain.lower())

    # Deduplicate
    unique_targets = list(dict.fromkeys(target_skills))
    
    courses = []
    seen_titles = set()

    # Find matching courses from catalog
    for skill in unique_targets:
        catalog_entries = COURSE_CATALOG.get(skill, [])
        for entry in catalog_entries:
            if entry["title"] not in seen_titles:
                # Mock match score for now, using relevance to gap
                match_score = 90 if skill in [s.lower() for s in (gap_skills or [])] else 75
                
                courses.append({
                    "title": entry["title"],
                    "url": entry["url"],
                    "platform": entry["platform"],
                    "platform_logo": entry["platform"].lower().replace(" ", "-"),
                    "difficulty": entry["difficulty"],
                    "duration": entry["duration"],
                    "rating": entry["rating"],
                    "match_score": int(match_score),
                    "skills_covered": entry.get("skills", []),
                    "reason": f"Highly relevant to your gap in {skill}."
                })
                seen_titles.add(entry["title"])

    # If few courses, add generic ones
    if len(courses) < 6:
        for entry in GENERIC_COURSES:
            if entry["title"] not in seen_titles:
                courses.append({
                    "title": entry["title"],
                    "url": entry["url"],
                    "platform": entry["platform"],
                    "platform_logo": entry["platform"].lower().replace(" ", "-"),
                    "difficulty": entry["difficulty"],
                    "duration": entry["duration"],
                    "rating": entry["rating"],
                    "match_score": 60,
                    "skills_covered": entry.get("skills", []),
                    "reason": "Foundational course for overall career growth."
                })
                seen_titles.add(entry["title"])

    # Sort by match score then rating
    courses.sort(key=lambda x: (x["match_score"], x["rating"]), reverse=True)
    
    return {
        "courses": courses[:15],
        "based_on": unique_targets[:10],
    }
