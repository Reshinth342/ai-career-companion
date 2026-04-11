from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

import auth
import models
import schemas
from ai.internship_matching import rank_internships_for_profile
from database import get_db


router = APIRouter(prefix="/api", tags=["Matching"])


@router.post("/match-score", response_model=schemas.MatchScoreResponse)
def match_score(
    payload: schemas.MatchScoreRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Complete your profile first.")

    query = db.query(models.Internship).options(joinedload(models.Internship.company)).filter(
        models.Internship.is_approved == True
    )

    if payload.internship_ids:
        query = query.filter(models.Internship.id.in_(payload.internship_ids))

    internships = query.all()
    ranked = rank_internships_for_profile(profile, internships, limit=payload.limit)

    return {
        "total": len(ranked),
        "results": ranked,
    }
