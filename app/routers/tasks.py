from fastapi import APIRouter, HTTPException, Depends
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate, TaskPatch
from app.models.task import Task
from sqlalchemy.orm import Session
from app.database import get_db
from datetime import datetime
from app.core.security import get_current_user
from app.models.user import User
from app.redis_client import redis_client
import json

router = APIRouter()



@router.get("/tasks")
def get_tasks(
    completed: bool | None = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cache_key = f"tasks:{current_user.id}"

    cached_tasks = redis_client.get(cache_key)

    if cached_tasks:
        return json.loads(cached_tasks)
    
    query = db.query(Task).filter(Task.owner_id == current_user.id)
    
    if completed is not None:
        query = query.filter(Task.completed == completed)
        
    tasks = query.offset(skip).limit(limit).all()
    redis_client.set(cache_key, json.dumps([
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "completed": t.completed,
            "task_date": str(t.task_date),
            "start_time": str(t.start_time),
            "end_time": str(t.end_time),
        }
        for t in tasks
    ]), ex=300)  
    return tasks



@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return task

@router.post("/task", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    new_task = Task(
        title=task.title,
        description=task.description,
        completed=False,
        task_date=task.task_date,
        start_time=task.start_time,
        end_time=task.end_time,
        owner_id=current_user.id,
        created_at=datetime.now(),
)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    redis_client.delete(f"tasks:{current_user.id}")
    return new_task

@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id, Task.owner_id == current_user.id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    db.delete(task)
    db.commit()
    redis_client.delete(f"tasks:{current_user.id}")

    return {
        "message": "Task deleted successfully"
    }

@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id, Task.owner_id == current_user.id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    task.title = task_update.title
    task.description = task_update.description
    task.completed = task_update.completed
    task.task_date = task_update.task_date
    task.start_time = task_update.start_time
    task.end_time = task_update.end_time

    db.commit()
    db.refresh(task)
    redis_client.delete(f"tasks:{current_user.id}")

    return task

@router.patch("/tasks/{task_id}", response_model=TaskResponse)
def patch_task(
    task_id: int,
    task_patch: TaskPatch,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id, Task.owner_id == current_user.id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    updates = task_patch.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    redis_client.delete(f"tasks:{current_user.id}")

    return task

@router.get("/redis-test")
def redis_test():
    redis_client.set("message", "Hello Redis")
    return {
        "message": redis_client.get("message")
    }