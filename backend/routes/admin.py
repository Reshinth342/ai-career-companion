from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from collections import Counter
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/admin", tags=["Admin"])


@router.get("/analytics", response_model=schemas.AnalyticsResponse)
def analytics(
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    total_students = db.query(models.User).filter(models.User.role == "student").count()
    total_internships = db.query(models.Internship).count()
    total_applications = db.query(models.Application).count()
    total_companies = db.query(models.Company).count()

    apps = db.query(models.Application).all()
    status_counts = Counter(a.status for a in apps)

    internships = db.query(models.Internship).all()
    domain_counts = Counter(i.domain for i in internships if i.domain)
    top_domains = [{"domain": d, "count": c} for d, c in domain_counts.most_common(10)]

    return schemas.AnalyticsResponse(
        total_students=total_students,
        total_internships=total_internships,
        total_applications=total_applications,
        total_companies=total_companies,
        applications_by_status=dict(status_counts),
        top_domains=top_domains
    )


@router.get("/students")
def list_students(
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    students = db.query(models.User).filter(models.User.role == "student").all()
    result = []
    for s in students:
        profile = s.profile
        result.append({
            "id": s.id,
            "email": s.email,
            "is_active": s.is_active,
            "full_name": profile.full_name if profile else "",
            "university": profile.university if profile else "",
            "skills": profile.skills if profile else "",
            "application_count": len(s.applications)
        })
    return result


@router.get("/companies")
def list_companies(db: Session = Depends(get_db), _: models.User = Depends(auth.require_admin)):
    return db.query(models.Company).all()


@router.post("/companies")
def create_company(
    name: str, industry: str = "", website: str = "", description: str = "",
    db: Session = Depends(get_db),
    _: models.User = Depends(auth.require_admin)
):
    company = models.Company(name=name, industry=industry, website=website, description=description)
    db.add(company)
    db.commit()
    db.refresh(company)
    return company
