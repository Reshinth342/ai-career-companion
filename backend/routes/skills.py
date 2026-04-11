"""
Skills route — skill gap analysis and career path prediction.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.skill_analyzer import analyze_skill_gaps
from ai.career_predictor import predict_career_paths

router = APIRouter(prefix="/api/skills", tags=["Skills"])


@router.get("/gap", response_model=schemas.SkillGapResponse)
def skill_gap(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please complete your profile first.")

    result = analyze_skill_gaps(profile, db)
    return result


@router.get("/career-paths", response_model=schemas.CareerPathResponse)
def career_paths(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please complete your profile first.")

    paths = predict_career_paths(profile)
    return schemas.CareerPathResponse(careers=paths)
