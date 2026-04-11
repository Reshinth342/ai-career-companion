from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from database import engine, SessionLocal
import models
from routes import auth, profile, internships, applications, recommendations, admin, skills, interactions
from routes import chatbot, courses, roadmap, projects, interview, notifications, resume
from routes import career_twin, navigator, gamification, predictive, github, timeline
from routes import mentor
from routes import dashboard
from routes import matching

# ── Create all DB tables ──────────────────────────────────────────────────────
models.Base.metadata.create_all(bind=engine)

# ── Seed data on startup ──────────────────────────────────────────────────────
from ai.seed_data import seed_database
with SessionLocal() as db:
    seed_database(db)

# ── FastAPI App ───────────────────────────────────────────────────────────────
app = FastAPI(
    title="AI Career Companion API",
    description="AI-powered career companion platform with resume AI, chatbot, course recommendations, skill gap analysis, and multi-domain support (IT, Medical, Agriculture, Business, Govt)",
    version="3.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register routers ──────────────────────────────────────────────────────────
app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(internships.router)
app.include_router(applications.router)
app.include_router(recommendations.router)
app.include_router(admin.router)
app.include_router(skills.router)
app.include_router(interactions.router)
app.include_router(chatbot.router)
app.include_router(courses.router)
app.include_router(roadmap.router)
app.include_router(projects.router)
app.include_router(interview.router)
app.include_router(notifications.router)
app.include_router(resume.router)
app.include_router(career_twin.router)
app.include_router(navigator.router)
app.include_router(gamification.router)
app.include_router(predictive.router)
app.include_router(github.router)
app.include_router(timeline.router)
app.include_router(mentor.router)
app.include_router(dashboard.router)
app.include_router(matching.router)

# ── Serve uploaded files ──────────────────────────────────────────────────────
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# ── Serve Frontend ────────────────────────────────────────────────────────────
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")


@app.get("/api/health")
def health():
    return {"status": "ok", "app": "InternHub AI"}
 
