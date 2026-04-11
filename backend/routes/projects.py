"""
Project ideas route.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.project_generator import generate_project_ideas

router = APIRouter(prefix="/api/projects", tags=["Projects"])


@router.get("/ideas", response_model=schemas.ProjectResponse)
def get_project_ideas(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    result = generate_project_ideas(profile)
    return schemas.ProjectResponse(**result)
