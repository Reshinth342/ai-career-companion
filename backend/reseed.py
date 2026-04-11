import sys
import os

# Add the current directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import engine, SessionLocal
import models
from ai.seed_data import seed_database

print("--- Manually Re-seeding Database ---")
# Create tables
models.Base.metadata.create_all(bind=engine)
print("Tables created.")

# Seed
with SessionLocal() as db:
    seed_database(db)
    
    # Create test student
    from auth import hash_password
    student_exists = db.query(models.User).filter(models.User.email == "student@gmail.com").first()
    if not student_exists:
        student = models.User(
            email="student@gmail.com",
            hashed_password=hash_password("student123"),
            role="student"
        )
        db.add(student)
        db.commit()
        
        profile = models.StudentProfile(
            user_id=student.id,
            full_name="Alex Johnson",
            university="Stanford University",
            degree="B.S. Computer Science",
            cgpa=3.9,
            preferred_domain="Machine Learning",
            skills="Python,PyTorch,SQL,React"
        )
        db.add(profile)
        db.commit()
        print("Test student created: student@gmail.com / student123")

print("Database seeded with real-world internships.")
print("--- Done ---")
