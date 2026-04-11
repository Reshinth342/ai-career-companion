"""
Gamification route — XP, levels, badges.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/gamification", tags=["Gamification"])

LEVEL_THRESHOLDS = [0, 100, 300, 600, 1000, 1500, 2200, 3000, 4000, 5500, 7500]
BADGE_RULES = {
    "profile_complete": {"name": "Profile Pro", "icon": "🎯", "check": lambda p: bool(p.full_name and p.skills and p.bio and p.preferred_domain)},
    "resume_uploaded": {"name": "Resume Ready", "icon": "📄", "check": lambda p: bool(p.resume_skills)},
    "skill_master": {"name": "Skill Collector", "icon": "⚡", "check": lambda p: len((p.skills or "").split(",")) >= 5},
    "domain_focused": {"name": "Path Finder", "icon": "🧭", "check": lambda p: bool(p.preferred_domain)},
}


def _calc_level(xp: int) -> tuple:
    level = 1
    for i, threshold in enumerate(LEVEL_THRESHOLDS):
        if xp >= threshold:
            level = i + 1
    next_xp = LEVEL_THRESHOLDS[level] if level < len(LEVEL_THRESHOLDS) else LEVEL_THRESHOLDS[-1] + 2000
    current_floor = LEVEL_THRESHOLDS[level - 1] if level - 1 < len(LEVEL_THRESHOLDS) else 0
    progress = int((xp - current_floor) / max(next_xp - current_floor, 1) * 100)
    return level, next_xp, min(100, max(0, progress))


@router.get("", response_model=schemas.GamificationResponse)
def get_gamification(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()

    # Calculate XP based on profile
    xp = 0
    badges = []
    if profile:
        # XP sources
        xp += 50 if profile.full_name else 0
        xp += 50 if profile.bio else 0
        xp += 100 if profile.resume_skills else 0
        xp += 50 if profile.preferred_domain else 0
        xp += len((profile.skills or "").split(",")) * 30
        xp += len((profile.interests or "").split(",")) * 10

        # Check badges
        for key, rule in BADGE_RULES.items():
            try:
                if rule["check"](profile):
                    badges.append(f"{rule['icon']} {rule['name']}")
            except Exception:
                pass

    # Chat activity bonus
    chat_count = db.query(models.ChatMessage).filter(
        models.ChatMessage.user_id == current_user.id,
        models.ChatMessage.role == "user",
    ).count()
    xp += min(chat_count * 10, 200)
    if chat_count >= 5:
        badges.append("💬 Chat Explorer")

    level, next_xp, progress = _calc_level(xp)

    return schemas.GamificationResponse(
        xp=xp,
        level=level,
        badges=badges,
        next_level_xp=next_xp,
        progress_pct=progress,
    )
