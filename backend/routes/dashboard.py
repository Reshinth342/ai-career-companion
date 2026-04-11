"""
GET /api/dashboard
Consolidated dashboard data based only on DB records + deterministic matching logic.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

import auth
import models
from ai.internship_matching import (
    build_resume_status,
    compute_career_score,
    extract_profile_skills,
    rank_internships_for_profile,
)
from ai.skill_analyzer import analyze_skill_gaps
from ai.course_recommender import recommend_courses
from database import get_db


router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("")
def get_dashboard(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()

    user_skills = sorted(extract_profile_skills(profile)) if profile else []

    user_info = {
        "id": current_user.id,
        "email": current_user.email,
        "name": profile.full_name if profile else "",
        "university": profile.university if profile else "",
        "skills": user_skills,
        "preferred_domain": profile.preferred_domain if profile else "",
        "preferred_location": profile.preferred_location if profile else "",
        "has_resume": bool(profile and profile.resume_path),
    }

    internships = db.query(models.Internship).options(joinedload(models.Internship.company)).filter(
        models.Internship.is_approved == True
    ).all()

    ranked = rank_internships_for_profile(profile, internships, limit=10) if profile else []

    top_internships = []
    for item in ranked[:6]:
        internship = item["internship"]
        company = internship.company
        top_internships.append(
            {
                "id": internship.id,
                "company_name": company.name if company else "Unknown",
                "role": internship.title,
                "location": "Remote" if internship.is_remote else (internship.location or "Not specified"),
                "match_score": item["match_score"],
                "apply_readiness": item["apply_readiness"],
                "why_this_internship": item["why_this_internship"],
                "matched_skills": item["matched_skills"],
                "missing_skills": item["missing_skills"],
                "skill_gap_suggestions": item["skill_gap_suggestions"],
                "component_scores": item["component_scores"],
                "stipend": internship.stipend,
                "duration": internship.duration,
                "domain": internship.domain,
                "is_remote": internship.is_remote,
            }
        )

    if profile:
        gap_data = analyze_skill_gaps(profile, db)
    else:
        gap_data = {
            "gap_skills": [],
            "overall_readiness": 0,
            "student_skills": [],
            "readiness_by_domain": {},
            "top_demand_skills": [],
        }

    resume_status = build_resume_status(profile, len(user_skills)) if profile else {
        "score": 0,
        "label": "Incomplete",
        "summary": "Complete your profile to unlock personalized recommendations.",
        "factors": {
            "summary": 0.0,
            "skills": 0.0,
            "education": 0.0,
            "resume_file": 0.0,
            "academic": 0.0,
        },
    }

    career_score = compute_career_score(profile, len(user_skills)) if profile else 0

    if ranked:
        avg_readiness = sum(item["apply_readiness"] for item in ranked[:5]) / min(5, len(ranked))
        overall_readiness = int(round((avg_readiness + resume_status["score"]) / 2))
    else:
        overall_readiness = resume_status["score"]

    app_count = db.query(models.Application).filter(
        models.Application.student_id == current_user.id
    ).count()

    # Course Recommendations
    gap_skills = [g["skill"] for g in gap_data.get("gap_skills", [])]
    course_data = recommend_courses(profile, gap_skills)
    courses = course_data.get("courses", [])

    # 4. Completed Courses
    completed_courses = db.query(models.UserCourse).filter(models.UserCourse.user_id == current_user.id).all()

    return {
        "user": user_info,
        "career_score": career_score,
        "top_internships": top_internships[:3], # Top 3 for hero/recs
        "top_courses": courses[:3],            # Top 3 for hero/recs
        "internship_feed": top_internships,    # Full feed
        "courses_feed": courses,               # Full course feed
        "completed_courses": completed_courses,
        "skill_gaps": gap_data.get("gap_skills", [])[:10],
        "resume_status": resume_status,
        "overall_readiness": overall_readiness,
        "stats": {
            "applications_sent": app_count,
            "recommendations_count": len(top_internships),
            "top_match": top_internships[0]["match_score"] if top_internships else 0,
            "overall_readiness": overall_readiness,
        },
        # Backward compatibility
        "recommendations": top_internships,
    }
