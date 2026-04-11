"""
Interaction tracking route — logs user behavior events.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/interactions", tags=["Interactions"])


@router.post("")
def log_interaction(
    data: schemas.InteractionCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    # Resolve domain from internship if provided
    domain = data.domain or ""
    if data.internship_id and not domain:
        internship = db.query(models.Internship).filter(
            models.Internship.id == data.internship_id
        ).first()
        if internship:
            domain = internship.domain or ""

    log = models.InteractionLog(
        user_id=current_user.id,
        internship_id=data.internship_id,
        event=data.event,
        value=data.value or 1.0,
        domain=domain,
    )
    db.add(log)
    db.commit()
    return {"message": "Interaction logged", "event": data.event}
