"""
Chatbot route — AI Career Chatbot conversations.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth
from database import get_db
from ai.chatbot import generate_chatbot_response

router = APIRouter(prefix="/api/chatbot", tags=["Chatbot"])


@router.post("/message", response_model=schemas.ChatResponse)
def send_message(
    req: schemas.ChatRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()

    # Save user message
    user_msg = models.ChatMessage(
        user_id=current_user.id,
        role="user",
        content=req.message,
    )
    db.add(user_msg)

    # Generate AI response
    result = generate_chatbot_response(req.message, profile)

    # Save assistant response
    bot_msg = models.ChatMessage(
        user_id=current_user.id,
        role="assistant",
        content=result["reply"],
    )
    db.add(bot_msg)
    db.commit()

    return schemas.ChatResponse(
        reply=result["reply"],
        suggestions=result.get("suggestions", []),
    )


@router.get("/history", response_model=schemas.ChatHistoryResponse)
def get_history(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    messages = db.query(models.ChatMessage).filter(
        models.ChatMessage.user_id == current_user.id
    ).order_by(models.ChatMessage.created_at.asc()).limit(100).all()

    return schemas.ChatHistoryResponse(
        messages=[schemas.ChatMessageOut.model_validate(m) for m in messages]
    )
