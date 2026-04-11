import sys
import os

# Add the current directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal
import models

with SessionLocal() as db:
    # Check Internships
    intern = db.query(models.Internship).first()
    print(f"--- Internships ---")
    if intern:
        print(f"Title: {intern.title}")
        print(f"Apply URL: {intern.apply_url}")
        print(f"Source: {intern.source}")
        print(f"Is Stipend: {intern.is_stipend}")
    else:
        print("No internships found!")

    # Check Student
    student = db.query(models.User).filter(models.User.email == "student@gmail.com").first()
    print(f"\n--- Student ---")
    if student:
        print(f"Email: {student.email}")
        profile = db.query(models.StudentProfile).filter(models.StudentProfile.user_id == student.id).first()
        if profile:
            print(f"Name: {profile.full_name}")
            print(f"Skills: {profile.skills}")
    else:
        print("Student user not found!")
