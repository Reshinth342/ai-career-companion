"""
AI Mentor route — Structured career mentoring conversations.
Implements the claude3.md prompt specification.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.career_mentor import generate_mentor_response

router = APIRouter(prefix="/api/mentor", tags=["AI Mentor"])


@router.post("/ask", response_model=schemas.MentorResponse)
def ask_mentor(
    req: schemas.MentorRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()

    # Save user message
    user_msg = models.ChatMessage(
        user_id=current_user.id,
        role="mentor_user",
        content=req.message,
    )
    db.add(user_msg)

    # Generate structured mentor response
    result = generate_mentor_response(req.message, profile, req.category)

    # Save assistant response (store full structured reply as content)
    reply_text = f"**Insight:** {result['insight']}\n\n"
    for step in result["steps"]:
        reply_text += f"**{step['action']}:** {step['detail']}\n"
    reply_text += f"\n💡 **Bonus Tip:** {result['bonus_tip']}"

    bot_msg = models.ChatMessage(
        user_id=current_user.id,
        role="mentor_assistant",
        content=reply_text,
    )
    db.add(bot_msg)
    db.commit()

    return schemas.MentorResponse(
        insight=result["insight"],
        steps=[schemas.MentorStep(**s) for s in result["steps"]],
        bonus_tip=result["bonus_tip"],
        category=result["category"],
        suggestions=result.get("suggestions", []),
    )


@router.get("/history", response_model=schemas.MentorHistoryResponse)
def get_mentor_history(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    messages = db.query(models.ChatMessage).filter(
        models.ChatMessage.user_id == current_user.id,
        models.ChatMessage.role.in_(["mentor_user", "mentor_assistant"]),
    ).order_by(models.ChatMessage.created_at.asc()).limit(100).all()

    return schemas.MentorHistoryResponse(
        messages=[schemas.ChatMessageOut(
            role="user" if m.role == "mentor_user" else "assistant",
            content=m.content,
            created_at=m.created_at,
        ) for m in messages]
    )
