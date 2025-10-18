# app/schemas.py

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .models import UserRole

# --- Base Schemas (for reuse) ---
class UserBase(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None
    role: UserRole

class UserCreate(UserBase):
    password: str # We'd hash this on creation

class User(UserBase):
    id: int
    class Config:
        orm_mode = True # Allows Pydantic to read data from ORM models

# --- Module 1: Onboarding ---
class GoalBase(BaseModel):
    goal_description: str
    interests: Optional[str] = None

class GoalCreate(GoalBase):
    pass

class Goal(GoalBase):
    id: int
    user_id: int
    class Config:
        orm_mode = True

class SoftSkillQuizBase(BaseModel):
    communication_style: str
    teamwork_ability: str
    
class SoftSkillQuizCreate(SoftSkillQuizBase):
    pass

class SoftSkillQuiz(SoftSkillQuizBase):
    id: int
    user_id: int
    class Config:
        orm_mode = True

# --- Module 2: FairPath ---
class TaskBenchmarkBase(BaseModel):
    task_name: str
    task_description: Optional[str] = None
    standardized_time_hours: float

class TaskBenchmarkCreate(TaskBenchmarkBase):
    pass

class TaskBenchmark(TaskBenchmarkBase):
    id: int
    class Config:
        orm_mode = True

class AssignedTaskBase(BaseModel):
    benchmark_task_id: int
    trainee_id: int
    manager_id: int
    manager_set_deadline: datetime

class AssignedTaskCreate(AssignedTaskBase):
    pass

class AssignedTask(AssignedTaskBase):
    id: int
    assigned_date: datetime
    status: str
    completion_date: Optional[datetime] = None
    benchmark_task: TaskBenchmark # Nested schema
    
    class Config:
        orm_mode = True
        
class TaskFeedbackBase(BaseModel):
    feedback_text: str
    rating: int

class TaskFeedbackCreate(TaskFeedbackBase):
    pass

class TaskFeedback(TaskFeedbackBase):
    id: int
    task_id: int
    user_id: int
    class Config:
        orm_mode = True

# AI Evaluation Response
class TaskEvaluation(BaseModel):
    task_id: int
    trainee_name: str
    manager_name: str
    task_name: str
    standardized_time_hours: float
    time_allocated_hours: float
    time_taken_hours: Optional[float] = None
    deadline_fairness: str # e.g., "Fair", "Strict", "Unrealistic"
    performance_insight: str # e.g., "Efficient", "Needs Support", "Overdue"
    ai_summary: str # AI summary of trainee feedback

# --- Module 3 & 4: Career & Skills ---
class SkillBase(BaseModel):
    name: str
    category: str
    
class SkillCreate(SkillBase):
    pass

class Skill(SkillBase):
    id: int
    class Config:
        orm_mode = True

class UserSkillCreate(BaseModel):
    skill_id: int
    level: str
    
class CareerPathSuggestion(BaseModel):
    current_role: str
    suggested_paths: List[str]
    skill_gaps: List[str]
    recommended_mentors: List[User] # List of User schemas
    ai_summary: str

class MentorMatch(BaseModel):
    mentor: User
    mentee: User
    status: str
    
# --- Module 5: Well-being ---
class ChatbotRequest(BaseModel):
    user_id: int
    message: str

class ChatbotResponse(BaseModel):
    response: str
    
class CorporateFeedbackCreate(BaseModel):
    category: str
    feedback_text: str
    is_anonymous: bool = False
    
class CorporateFeedback(CorporateFeedbackCreate):
    id: int
    user_id: Optional[int] # Optional if anonymous
    class Config:
        orm_mode = True