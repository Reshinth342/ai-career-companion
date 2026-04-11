from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
import os, shutil
from datetime import datetime
import models, schemas, auth
from database import get_db
from ai.course_recommender import recommend_courses
from ai.skill_analyzer import analyze_skill_gaps

router = APIRouter(prefix="/api/courses", tags=["Courses"])

UPLOAD_CERT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "uploads", "certificates")
os.makedirs(UPLOAD_CERT_DIR, exist_ok=True)


@router.get("/recommendations", response_model=schemas.CourseRecommendationResponse)
def get_courses(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Complete your profile first.")

    # Get gap skills from skill analyzer
    gap_data = analyze_skill_gaps(profile, db)
    gap_skill_names = [g["skill"] for g in gap_data.get("gap_skills", [])]

    result = recommend_courses(profile, gap_skill_names)
    
    # Filter out courses user already completed
    completed = db.query(models.UserCourse).filter(models.UserCourse.user_id == current_user.id).all()
    completed_titles = [c.course_title for c in completed]
    
    filtered_courses = [c for c in result["courses"] if c["title"] not in completed_titles]
    result["courses"] = filtered_courses
    
    return schemas.CourseRecommendationResponse(**result)


@router.post("/verify", response_model=schemas.UserCourseOut)
def verify_course(
    course_title: str = Form(...),
    platform: str = Form(...),
    certificate: UploadFile = File(...),
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    """Upload certificate and mark course as completed."""
    # Save file
    file_ext = certificate.filename.split(".")[-1]
    filename = f"cert_{current_user.id}_{int(datetime.now().timestamp())}.{file_ext}"
    file_path = os.path.join(UPLOAD_CERT_DIR, filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(certificate.file, buffer)
    
    cert_relative_path = f"/uploads/certificates/{filename}"
    
    # Create UserCourse record
    user_course = models.UserCourse(
        user_id=current_user.id,
        course_title=course_title,
        platform=platform,
        status="verified",
        certificate_path=cert_relative_path,
        completed_at=datetime.now()
    )
    db.add(user_course)
    db.commit()
    db.refresh(user_course)
    
    # Award some XP for verification (Gamification Part)
    gamify = db.query(models.UserGamification).filter(models.UserGamification.user_id == current_user.id).first()
    if gamify:
        gamify.xp += 100
        if gamify.xp >= gamify.level * 500:
            gamify.level += 1
        db.commit()

    return user_course


@router.get("/completed", response_model=list[schemas.UserCourseOut])
def get_completed_courses(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    return db.query(models.UserCourse).filter(models.UserCourse.user_id == current_user.id).all()
