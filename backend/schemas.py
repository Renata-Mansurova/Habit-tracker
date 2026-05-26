from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class HabitCreate(BaseModel):
    
    name: str
    notes: Optional[str] = None
    priority: Optional[str] = None
    frequency: Optional[str] = None
    completed: bool = False
    
    model_config = ConfigDict(from_attributes=True)

class HabitResponse(BaseModel):
    
    id: int
    name: str
    notes: Optional[str] = None
    priority: Optional[str] = None
    frequency: Optional[str] = None
    completed: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class HabitUpdate(BaseModel):

    name: Optional[str] = None
    notes: Optional[str] = None
    priority: Optional[str] = None
    frequency: Optional[str] = None
    completed: Optional[bool] = None

    model_config = ConfigDict(from_attributes=True)