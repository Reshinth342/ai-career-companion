"""
Career Timeline route.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.timeline_generator import generate_timeline

router = APIRouter(prefix="/api/timeline", tags=["Timeline"])


@router.get("", response_model=schemas.TimelineResponse)
def get_timeline(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    result = generate_timeline(profile)
    return schemas.TimelineResponse(**result)
