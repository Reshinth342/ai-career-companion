"""
Career roadmap route.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.roadmap_generator import generate_roadmap

router = APIRouter(prefix="/api/roadmap", tags=["Roadmap"])


@router.get("", response_model=schemas.RoadmapResponse)
def get_roadmap(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    domain = (profile.preferred_domain or "Software Development") if profile else "Software Development"
    result = generate_roadmap(domain, profile)
    return schemas.RoadmapResponse(**result)


@router.get("/{domain}", response_model=schemas.RoadmapResponse)
def get_roadmap_by_domain(domain: str):
    result = generate_roadmap(domain)
    return schemas.RoadmapResponse(**result)


@router.post("", response_model=schemas.RoadmapResponse)
def post_roadmap(
    body: schemas.RoadmapRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    """POST /api/roadmap — accepts { "goal": "..." } per claude3 spec."""
    result = generate_roadmap(body.goal)
    return schemas.RoadmapResponse(**result)
