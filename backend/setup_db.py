import sys
import os

# Add the current directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import engine, SessionLocal, Base
import models
from ai.seed_data import seed_database
from auth import hash_password

def setup():
    db_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "internship.db")
    if os.path.exists(db_file):
        os.remove(db_file)
        print(f"Deleted old database: {db_file}")

    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    
    with SessionLocal() as db:
        print("Seeding internships...")
        seed_database(db)
        
        print("Creating test student...")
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

    print("--- Database Setup Complete ---")

if __name__ == "__main__":
    setup()
