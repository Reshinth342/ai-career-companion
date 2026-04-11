"""
Interview preparation route.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db
from ai.interview_ai import get_interview_questions, evaluate_answer

router = APIRouter(prefix="/api/interview", tags=["Interview"])


@router.get("/questions", response_model=schemas.InterviewQuestionsResponse)
def interview_questions(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    domain = (profile.preferred_domain or "General") if profile else "General"
    result = get_interview_questions(domain)
    return schemas.InterviewQuestionsResponse(**result)


@router.post("/feedback", response_model=schemas.InterviewFeedbackResponse)
def interview_feedback(
    req: schemas.InterviewAnswerRequest,
    current_user: models.User = Depends(auth.get_current_user),
):
    result = evaluate_answer(req.question, req.answer, req.question_id)
    return schemas.InterviewFeedbackResponse(**result)
