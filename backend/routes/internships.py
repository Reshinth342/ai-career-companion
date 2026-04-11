from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/internships", tags=["Internships"])


@router.get("", response_model=List[schemas.InternshipResponse])
def list_internships(
    search: Optional[str] = Query(None),
    domain: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    is_remote: Optional[bool] = Query(None),
    min_stipend: Optional[int] = Query(None),
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    q = db.query(models.Internship).options(joinedload(models.Internship.company)).filter(
        models.Internship.is_approved == True
    )
    if search:
        q = q.filter(
            models.Internship.title.ilike(f"%{search}%") |
            models.Internship.description.ilike(f"%{search}%") |
            models.Internship.requirements.ilike(f"%{search}%")
        )
    if domain:
        q = q.filter(models.Internship.domain.ilike(f"%{domain}%"))
    if location:
        q = q.filter(models.Internship.location.ilike(f"%{location}%"))
    if is_remote is not None:
        q = q.filter(models.Internship.is_remote == is_remote)
    if min_stipend is not None:
        q = q.filter(models.Internship.stipend >= min_stipend)

    return q.offset(skip).limit(limit).all()


@router.get("/{internship_id}", response_model=schemas.InternshipResponse)
def get_internship(internship_id: int, db: Session = Depends(get_db)):
    internship = db.query(models.Internship).options(
        joinedload(models.Internship.company)
    ).filter(models.Internship.id == internship_id).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")
    return internship


@router.post("", response_model=schemas.InternshipResponse)
def create_internship(
    data: schemas.InternshipCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    internship = models.Internship(**data.model_dump())
    db.add(internship)
    db.commit()
    db.refresh(internship)
    return internship


@router.put("/{internship_id}", response_model=schemas.InternshipResponse)
def update_internship(
    internship_id: int,
    data: schemas.InternshipCreate,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    internship = db.query(models.Internship).filter(models.Internship.id == internship_id).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")
    for field, value in data.model_dump().items():
        setattr(internship, field, value)
    db.commit()
    db.refresh(internship)
    return internship


@router.delete("/{internship_id}")
def delete_internship(
    internship_id: int,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    internship = db.query(models.Internship).filter(models.Internship.id == internship_id).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")
    db.delete(internship)
    db.commit()
    return {"message": "Internship deleted"}


@router.patch("/{internship_id}/approve")
def approve_internship(
    internship_id: int,
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    internship = db.query(models.Internship).filter(models.Internship.id == internship_id).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")
    internship.is_approved = not internship.is_approved
    db.commit()
    return {"message": "Status toggled", "is_approved": internship.is_approved}
@router.post("/{internship_id}/click")
def track_internship_click(
    internship_id: int,
    db: Session = Depends(get_db),
    user: models.User = Depends(auth.get_current_user)
):
    internship = db.query(models.Internship).filter(models.Internship.id == internship_id).first()
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")
    
    # Check if already redirected
    existing = db.query(models.Application).filter(
        models.Application.student_id == user.id,
        models.Application.internship_id == internship_id
    ).first()
    
    if not existing:
        app = models.Application(
            student_id=user.id,
            internship_id=internship_id,
            status="Redirected",
            cover_letter="External Application Redirection"
        )
        db.add(app)
        
        # Also log to interaction logs for ML
        log = models.InteractionLog(
            user_id=user.id,
            internship_id=internship_id,
            event="click",
            domain=internship.domain
        )
        db.add(log)
        db.commit()
    
    return {"message": "Click tracked", "redirect_url": internship.apply_url}
