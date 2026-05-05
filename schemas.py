from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False

class TaskCreate(TaskBase):
    
    pass

class TaskResponse(TaskBase):
    id: int
    created: Optional[datetime] = None

    class Config:
        from_attributes = True # Allows Pydantic to read SQLAlchemy objects
