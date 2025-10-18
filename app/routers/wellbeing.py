# app/routers/wellbeing.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..services import ai_service
from typing import Optional

router = APIRouter(
    prefix="/wellbeing",
    tags=["Module 5: Well-being"]
)

@router.post("/chatbot", response_model=schemas.ChatbotResponse)
def chat_with_bot(request: schemas.ChatbotRequest):
    ai_response = ai_service.get_chatbot_response(request.message)
    return schemas.ChatbotResponse(response=ai_response)

@router.post("/feedback-loop", response_model=schemas.CorporateFeedback)
def submit_corporate_feedback(feedback: schemas.CorporateFeedbackCreate, user_id: Optional[int] = None, db: Session = Depends(get_db)):
    
    user_id_to_store = None
    if not feedback.is_anonymous:
        if not user_id:
            raise HTTPException(status_code=400, detail="user_id is required if not anonymous")
        user_id_to_store = user_id

    db_feedback = models.CorporateFeedback(
        category=feedback.category,
        feedback_text=feedback.feedback_text,
        is_anonymous=feedback.is_anonymous,
        user_id=user_id_to_store
    )
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback