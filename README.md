# InternHub AI — Complete AI Internship Recommendation Platform

A production-ready, 3-layer web platform that recommends internships to students using a **Hybrid AI engine** (Content-Based + Collaborative Filtering).

## 🚀 Quick Start

```bat
# Double-click start.bat  OR run from PowerShell:
.\start.bat
```

Then open **`frontend/index.html`** in your browser.

| URL | Description |
|-----|-------------|
| `http://localhost:8000/docs` | FastAPI Swagger UI (all endpoints) |
| `frontend/index.html` | Landing page / Login / Register |
| `frontend/dashboard.html` | AI Recommendations dashboard |
| `frontend/profile.html` | Student profile & resume upload |
| `frontend/internships.html` | Browse & filter all internships |
| `frontend/admin.html` | Admin panel |

## 🔑 Default Admin Account
```
Email:    admin@internhub.com
Password: admin123
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│              Presentation Layer (Frontend)           │
│  index.html · dashboard.html · profile.html         │
│  internships.html · admin.html                      │
│  Vanilla HTML/CSS/JS · Glassmorphism Dark UI        │
└──────────────────┬──────────────────────────────────┘
                   │ REST API (JWT Auth)
┌──────────────────▼──────────────────────────────────┐
│           Application Layer (FastAPI Backend)        │
│  /api/auth · /api/profile · /api/internships        │
│  /api/applications · /api/recommendations · /admin  │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│     Data + AI Layer (SQLite + Python AI Engine)     │
│  SQLAlchemy ORM · Hybrid Recommender · Resume NLP   │
│  Content-Based (TF-IDF) · Collaborative Filtering   │
└─────────────────────────────────────────────────────┘
```

## 📁 Folder Structure

```
ai f/
├── start.bat              # One-click launcher
├── frontend/
│   ├── index.html         # Landing + auth
│   ├── dashboard.html     # Student AI dashboard
│   ├── profile.html       # Profile & resume upload
│   ├── internships.html   # Browse & filter
│   ├── admin.html         # Admin panel
│   ├── css/style.css      # Design system
│   └── js/
│       ├── api.js         # JWT fetch wrapper
│       └── auth.js        # Login/register/guard
├── backend/
│   ├── main.py            # FastAPI entry point
│   ├── models.py          # SQLAlchemy ORM models
│   ├── database.py        # DB engine + session
│   ├── auth.py            # JWT + bcrypt
│   ├── schemas.py         # Pydantic schemas
│   ├── requirements.txt
│   ├── routes/
│   │   ├── auth.py
│   │   ├── profile.py
│   │   ├── internships.py
│   │   ├── applications.py
│   │   ├── recommendations.py
│   │   └── admin.py
│   └── ai/
│       ├── resume_parser.py   # PDF → skills (NLP)
│       ├── recommender.py     # Hybrid AI engine
│       └── seed_data.py       # 10 companies, 20 internships
└── uploads/
    └── resumes/           # Student PDF resumes
```

## 🧠 AI Recommendation Engine

The recommendation system uses a **Hybrid approach**:

| Component | Method | Weight |
|-----------|--------|--------|
| Content-Based | Cosine similarity between student skills & internship requirements | 70% |
| Collaborative | Item-based: what similar students applied to | 30% |
| Bonuses | Domain match (+15%), Location match (+10%), CGPA (+5%) | Added |

## 🔒 Security
- JWT tokens (24h expiry) for all API calls
- bcrypt password hashing
- Role-based access (student / admin)
- File type validation for resume uploads

## 🗄️ Database Tables
- `users` — accounts with role (student/admin)
- `student_profiles` — skills, interests, CGPA, preferences
- `companies` — company info
- `internships` — listings with requirements
- `applications` — student ↔ internship with status
- `recommendation_logs` — AI recommendation history

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register user |
| POST | `/api/auth/login` | Get JWT token |
| GET/PUT | `/api/profile/me` | View/update profile |
| POST | `/api/profile/resume` | Upload PDF, extract skills |
| GET | `/api/internships` | List/search/filter |
| POST | `/api/internships` | Create (admin) |
| GET | `/api/recommendations` | AI recommendations |
| POST | `/api/applications` | Apply |
| GET | `/api/admin/analytics` | Platform analytics |
