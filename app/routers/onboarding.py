# app/routers/onboarding.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(
    prefix="/onboarding",
    tags=["Module 1: Onboarding"]
)

# In a real app, you'd have a User creation endpoint (e.g., POST /users)
# For now, we'll focus on adding onboarding data to an *existing* user.

@router.post("/users/{user_id}/goals", response_model=schemas.Goal)
def create_user_goals(user_id: int, goal: schemas.GoalCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
        
    db_goal = models.CareerGoal(**goal.dict(), user_id=user_id)
    db.add(db_goal)
    db.commit()
    db.refresh(db_goal)
    return db_goal

@router.post("/users/{user_id}/soft-skills", response_model=schemas.SoftSkillQuiz)
def create_soft_skill_quiz(user_id: int, quiz: schemas.SoftSkillQuizCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
        
    db_quiz = models.SoftSkillQuiz(**quiz.dict(), user_id=user_id)
    db.add(db_quiz)
    db.commit()
    db.refresh(db_quiz)
    return db_quiz

@router.get("/users/{user_id}/profile", response_model=schemas.User)
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    # Here you could also fetch and return goals, skills, etc.
    return db_user