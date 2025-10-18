# app/models.py

from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, Enum
from sqlalchemy.orm import relationship
from .database import Base
import datetime
import enum

class UserRole(str, enum.Enum):
    trainee = "trainee"
    manager = "manager"
    hr = "hr"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String)
    hashed_password = Column(String) # We'd add auth later
    role = Column(Enum(UserRole), default=UserRole.trainee)
    
    # Relationships
    goals = relationship("CareerGoal", back_populates="owner")
    assigned_tasks = relationship("AssignedTask", foreign_keys="[AssignedTask.trainee_id]", back_populates="trainee")
    managed_tasks = relationship("AssignedTask", foreign_keys="[AssignedTask.manager_id]", back_populates="manager")
    skills = relationship("UserSkill", back_populates="user")
    mentor_matches = relationship("Mentorship", foreign_keys="[Mentorship.mentee_id]", back_populates="mentee")
    mentee_matches = relationship("Mentorship", foreign_keys="[Mentorship.mentor_id]", back_populates="mentor")

# --- Module 1: Onboarding ---
class CareerGoal(Base):
    __tablename__ = "career_goals"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    goal_description = Column(Text)
    interests = Column(Text) # e.g., "AI, logistics, project management"
    
    owner = relationship("User", back_populates="goals")

class SoftSkillQuiz(Base):
    __tablename__ = "soft_skill_quizzes"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    communication_style = Column(String)
    teamwork_ability = Column(String)
    # ... other quiz fields ...
    
# --- Module 2: FairPath Engine ---
class TaskBenchmark(Base):
    __tablename__ = "task_benchmarks"
    id = Column(Integer, primary_key=True, index=True)
    task_name = Column(String, unique=True, nullable=False)
    task_description = Column(Text)
    # This is the "hidden" time, in hours
    standardized_time_hours = Column(Float, nullable=False) 

class AssignedTask(Base):
    __tablename__ = "assigned_tasks"
    id = Column(Integer, primary_key=True, index=True)
    benchmark_task_id = Column(Integer, ForeignKey("task_benchmarks.id"))
    trainee_id = Column(Integer, ForeignKey("users.id"))
    manager_id = Column(Integer, ForeignKey("users.id"))
    
    assigned_date = Column(DateTime, default=datetime.datetime.utcnow)
    manager_set_deadline = Column(DateTime, nullable=False)
    completion_date = Column(DateTime, nullable=True)
    
    status = Column(String, default="pending") # e.g., pending, in_progress, completed, overdue
    
    # Relationships
    benchmark_task = relationship("TaskBenchmark")
    trainee = relationship("User", foreign_keys=[trainee_id], back_populates="assigned_tasks")
    manager = relationship("User", foreign_keys=[manager_id], back_populates="managed_tasks")
    feedback = relationship("TaskFeedback", back_populates="task")

class TaskFeedback(Base):
    __tablename__ = "task_feedback"
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("assigned_tasks.id"))
    user_id = Column(Integer, ForeignKey("users.id")) # Person giving feedback
    feedback_text = Column(Text)
    rating = Column(Integer) # e.g., 1-5
    
    task = relationship("AssignedTask", back_populates="feedback")
    
# --- Module 3 & 4: Career & Skills ---
class Skill(Base):
    __tablename__ = "skills"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    category = Column(String) # e.g., "Technical", "Soft Skill", "Logistics"

class UserSkill(Base):
    __tablename__ = "user_skills"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    skill_id = Column(Integer, ForeignKey("skills.id"))
    level = Column(String) # e.g., "Beginner", "Intermediate", "Expert"
    
    user = relationship("User", back_populates="skills")
    skill = relationship("Skill")

class Mentorship(Base):
    __tablename__ = "mentorships"
    id = Column(Integer, primary_key=True, index=True)
    mentor_id = Column(Integer, ForeignKey("users.id"))
    mentee_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending") # e.g., pending, active, completed
    
    mentor = relationship("User", foreign_keys=[mentor_id], back_populates="mentee_matches")
    mentee = relationship("User", foreign_keys=[mentee_id], back_populates="mentor_matches")
    
# --- Module 5: Well-being ---
class CorporateFeedback(Base):
    __tablename__ = "corporate_feedback"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category = Column(String) # e.g., "Work-Life", "Culture", "Tools"
    feedback_text = Column(Text)
    is_anonymous = Column(Integer, default=0) # 0 for false, 1 for true