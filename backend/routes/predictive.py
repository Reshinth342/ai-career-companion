"""
Predictive Intelligence route.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.predictive_engine import get_skill_trends, predict_career_success

router = APIRouter(prefix="/api/predictive", tags=["Predictive"])


@router.get("/trends", response_model=schemas.PredictiveTrendsResponse)
def skill_trends(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    user_skills = []
    if profile and profile.skills:
        user_skills = [s.strip() for s in profile.skills.split(",") if s.strip()]
    result = get_skill_trends(user_skills)
    return schemas.PredictiveTrendsResponse(**result)


@router.get("/success", response_model=schemas.PredictiveSuccessResponse)
def career_success(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        return schemas.PredictiveSuccessResponse(
            success_score=10, grade="D",
            prediction="Complete your profile to get a career success prediction.",
            factors={},
        )
    result = predict_career_success(profile)
    return schemas.PredictiveSuccessResponse(**result)
