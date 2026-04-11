from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload
from typing import List

import auth
import models
import schemas
from ai.internship_matching import rank_internships_for_profile
from database import get_db


router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.get("", response_model=List[schemas.InternshipWithScore])
def recommendations(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()

    internships = db.query(models.Internship).options(
        joinedload(models.Internship.company)
    ).filter(models.Internship.is_approved == True).all()

    ranked = rank_internships_for_profile(profile, internships, limit=30) if profile else []

    for item in ranked[:10]:
        internship = item["internship"]
        existing_log = db.query(models.RecommendationLog).filter(
            models.RecommendationLog.user_id == current_user.id,
            models.RecommendationLog.internship_id == internship.id
        ).first()
        if not existing_log:
            db.add(models.RecommendationLog(
                user_id=current_user.id,
                internship_id=internship.id,
                score=item["match_score"] / 100.0,
                method="weighted_match_v1"
            ))
    db.commit()

    response: List[schemas.InternshipWithScore] = []
    for item in ranked:
        component = item["component_scores"]
        explanation = {
            "reasons": item["why_this_internship"],
            "feature_contributions": {
                "skill_match": component["skill_match"] / 100.0,
                "resume_quality": component["resume_quality"] / 100.0,
                "interest_match": component["interest_match"] / 100.0,
                "location_match": component["location_match"] / 100.0,
            },
            "skill_overlap": {
                "matching_skills": item["matched_skills"],
                "missing_skills": item["missing_skills"],
                "match_percent": component["skill_match"],
            },
            "summary": item["why_this_internship"][0] if item["why_this_internship"] else "Recommended for your profile",
        }

        response.append(
            schemas.InternshipWithScore(
                internship=item["internship"],
                score=item["match_score"] / 100.0,
                match_percent=item["match_score"],
                explanation=explanation,
                success_probability=item["apply_readiness"],
            )
        )

    return response
