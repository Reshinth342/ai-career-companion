"""
Digital Career Twin route.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.career_twin import simulate_career_twin

router = APIRouter(prefix="/api/career-twin", tags=["Career Twin"])


@router.get("", response_model=schemas.CareerTwinResponse)
def get_career_twin(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    result = simulate_career_twin(profile)
    return schemas.CareerTwinResponse(**result)
