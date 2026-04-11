from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/applications", tags=["Applications"])


@router.post("", response_model=schemas.ApplicationResponse)
def apply(
    data: schemas.ApplicationCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    # Check internship exists
    internship = db.query(models.Internship).filter(
        models.Internship.id == data.internship_id,
        models.Internship.is_approved == True
    ).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")

    # Check duplicate
    existing = db.query(models.Application).filter(
        models.Application.student_id == current_user.id,
        models.Application.internship_id == data.internship_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already applied to this internship")

    application = models.Application(
        student_id=current_user.id,
        internship_id=data.internship_id,
        cover_letter=data.cover_letter
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application


@router.get("/me", response_model=List[schemas.ApplicationResponse])
def my_applications(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    return db.query(models.Application).options(
        joinedload(models.Application.internship).joinedload(models.Internship.company)
    ).filter(models.Application.student_id == current_user.id).all()


@router.get("/admin/all")
def all_applications(
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    apps = db.query(models.Application).options(
        joinedload(models.Application.internship),
        joinedload(models.Application.student)
    ).all()
    result = []
    for a in apps:
        result.append({
            "id": a.id,
            "student_email": a.student.email if a.student else "",
            "internship_title": a.internship.title if a.internship else "",
            "status": a.status,
            "applied_at": str(a.applied_at)
        })
    return result


@router.patch("/{application_id}/status")
def update_status(
    application_id: int,
    status: str,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    valid = {"applied", "shortlisted", "rejected", "accepted"}
    if status not in valid:
        raise HTTPException(status_code=400, detail=f"Status must be one of {valid}")
    app = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    app.status = status
    db.commit()
    return {"message": "Status updated", "status": status}
