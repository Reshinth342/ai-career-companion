"""
Career Navigator route.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.career_navigator import calculate_readiness

router = APIRouter(prefix="/api/navigator", tags=["Navigator"])


@router.get("", response_model=schemas.NavigatorResponse)
def get_navigator(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Complete your profile first.")
    result = calculate_readiness(profile, db)
    return schemas.NavigatorResponse(**result)
