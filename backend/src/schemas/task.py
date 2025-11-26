# backend/src/schemas/task.py
from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    deadline: Optional[datetime] = None

class TaskCreate(TaskBase):
    column_id: int
    assignee_id: Optional[int] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    column_id: Optional[int] = None
    assignee_id: Optional[int] = None

class TaskOut(TaskBase):
    id: int
    status: str
    created_at: datetime
    assignee_id: Optional[int]
    column_id: int

    class Config:
        from_attributes = True