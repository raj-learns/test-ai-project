from datetime import date, time, datetime
from pydantic import BaseModel
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    description: str
    task_date: date
    start_time: time
    end_time: time


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    task_date: date
    start_time: time
    end_time: time
    created_at: datetime

    class Config:
        from_attributes = True


class TaskUpdate(BaseModel):
    title: str
    description: str
    completed: bool
    task_date: date
    start_time: time
    end_time: time


class TaskPatch(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    task_date: Optional[date] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None