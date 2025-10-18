# app/routers/career.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..services import ai_service
from typing import List

router = APIRouter(
    prefix="/career",
    tags=["Module 3 & 4: Career & Skills"]
)

# --- Skill Management ---
@router.post("/skills", response_model=schemas.Skill)
def create_skill(skill: schemas.SkillCreate, db: Session = Depends(get_db)):
    # (Admin/HR) Add a new skill to the global list
    db_skill = models.Skill(**skill.dict())
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill

@router.post("/users/{user_id}/skills", response_model=schemas.User)
def add_skill_to_user(user_id: int, user_skill: schemas.UserSkillCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    if not db.query(models.Skill).filter(models.Skill.id == user_skill.skill_id).first():
        raise HTTPException(status_code=404, detail="Skill not found")

    db_user_skill = models.UserSkill(
        user_id=user_id,
        skill_id=user_skill.skill_id,
        level=user_skill.level
    )
    db.add(db_user_skill)
    db.commit()
    db.refresh(db_user)
    return db_user

# --- Career Navigator (AI) ---
@router.get("/users/{user_id}/pathway", response_model=schemas.CareerPathSuggestion)
def get_ai_career_path(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    # 1. Gather User Data
    goals = db.query(models.CareerGoal).filter(models.CareerGoal.user_id == user_id).first()
    user_skills_db = db.query(models.UserSkill).filter(models.UserSkill.user_id == user_id).all()
    
    user_skills_list = [us.skill.name for us in user_skills_db]
    user_goals_str = goals.goal_description if goals else "No goals specified."
    current_role = db_user.role.value # Simplified, in real app this would be a proper job title
    
    # 2. Call AI Service
    ai_advice = ai_service.generate_career_path_advice(
        user_goals=user_goals_str,
        user_skills=user_skills_list,
        current_role=current_role
    )
    
    # 3. Find Mentors (Simplified: finds managers or HR)
    mentors = db.query(models.User).filter(
        models.User.role.in_([models.UserRole.manager, models.UserRole.hr])
    ).limit(3).all()
    
    # 4. Parse AI response (simplified for hackathon)
    # In a real app, you'd ask the LLM for JSON output and parse it
    suggested_paths = ["AI Path 1 (from text)", "AI Path 2 (from text)"]
    skill_gaps = ["AI Skill Gap 1 (from text)", "AI Skill Gap 2 (from text)"]

    return schemas.CareerPathSuggestion(
        current_role=current_role,
        suggested_paths=suggested_paths,
        skill_gaps=skill_gaps,
        recommended_mentors=mentors,
        ai_summary=ai_advice
    )