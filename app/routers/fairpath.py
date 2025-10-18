# app/routers/fairpath.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..services import ai_service
from datetime import datetime

router = APIRouter(
    prefix="/fairpath",
    tags=["Module 2: FairPath Engine"]
)

# --- Admin/HR: Create Benchmarks ---
@router.post("/benchmarks", response_model=schemas.TaskBenchmark)
def create_task_benchmark(task: schemas.TaskBenchmarkCreate, db: Session = Depends(get_db)):
    db_task = models.TaskBenchmark(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

# --- Manager: Assign Tasks ---
@router.post("/tasks/assign", response_model=schemas.AssignedTask)
def assign_task(task: schemas.AssignedTaskCreate, db: Session = Depends(get_db)):
    # Check if trainee, manager, and benchmark task exist
    if not db.query(models.User).filter(models.User.id == task.trainee_id).first():
        raise HTTPException(status_code=404, detail="Trainee not found")
    if not db.query(models.User).filter(models.User.id == task.manager_id).first():
        raise HTTPException(status_code=404, detail="Manager not found")
    if not db.query(models.TaskBenchmark).filter(models.TaskBenchmark.id == task.benchmark_task_id).first():
        raise HTTPException(status_code=404, detail="Benchmark task not found")
        
    db_task = models.AssignedTask(**task.dict(), status="pending")
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

# --- Trainee: Complete Task & Give Feedback ---
@router.put("/tasks/{task_id}/complete", response_model=schemas.AssignedTask)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(models.AssignedTask).filter(models.AssignedTask.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
        
    db_task.completion_date = datetime.utcnow()
    db_task.status = "completed"
    db.commit()
    db.refresh(db_task)
    return db_task

@router.post("/tasks/{task_id}/feedback", response_model=schemas.TaskFeedback)
def submit_task_feedback(task_id: int, feedback: schemas.TaskFeedbackCreate, user_id: int, db: Session = Depends(get_db)):
    # user_id would come from auth, but we pass it as query param for hackathon
    db_task = db.query(models.AssignedTask).filter(models.AssignedTask.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db_feedback = models.TaskFeedback(
        **feedback.dict(),
        task_id=task_id,
        user_id=user_id 
    )
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback

# --- AI Evaluation Core ---
@router.get("/tasks/{task_id}/evaluation", response_model=schemas.TaskEvaluation)
def get_task_evaluation(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(models.AssignedTask).filter(models.AssignedTask.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Assigned task not found")

    # --- This is the Core "FairPath" Logic ---
    std_time = db_task.benchmark_task.standardized_time_hours
    
    time_allocated_delta = db_task.manager_set_deadline - db_task.assigned_date
    time_allocated_hours = time_allocated_delta.total_seconds() / 3600
    
    time_taken_hours = None
    if db_task.completion_date:
        time_taken_delta = db_task.completion_date - db_task.assigned_date
        time_taken_hours = time_taken_delta.total_seconds() / 3600

    # 1. Evaluate Deadline Fairness
    fairness = "Fair"
    if time_allocated_hours < std_time:
        fairness = "Unrealistic (Manager set deadline shorter than standard)"
    elif time_allocated_hours < (std_time * 1.2):
        fairness = "Strict"
    
    # 2. Evaluate Performance
    performance = "In Progress"
    if db_task.status == "completed" and time_taken_hours:
        if time_taken_hours <= std_time:
            performance = "Excellent (Completed faster than standard)"
        elif time_taken_hours <= time_allocated_hours:
            performance = "Good (Completed within manager's deadline)"
        else:
            performance = "Completed (but missed manager's deadline)"
    elif db_task.status == "pending" and datetime.utcnow() > db_task.manager_set_deadline:
        performance = "Overdue"
        db_task.status = "overdue" # Update status
        db.commit()

    # 3. Get AI Summary of Feedback
    trainee_feedback = db.query(models.TaskFeedback).filter(
        models.TaskFeedback.task_id == task_id
    ).first()
    
    ai_summary = "No trainee feedback submitted yet."
    if trainee_feedback:
        ai_summary = ai_service.summarize_task_feedback(
            feedback_text=trainee_feedback.feedback_text,
            trainee_name=db_task.trainee.full_name,
            performance_insight=performance
        )

    return schemas.TaskEvaluation(
        task_id=db_task.id,
        trainee_name=db_task.trainee.full_name,
        manager_name=db_task.manager.full_name,
        task_name=db_task.benchmark_task.task_name,
        standardized_time_hours=std_time,
        time_allocated_hours=time_allocated_hours,
        time_taken_hours=time_taken_hours,
        deadline_fairness=fairness,
        performance_insight=performance,
        ai_summary=ai_summary
    )