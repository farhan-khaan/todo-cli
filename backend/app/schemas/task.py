"""Task Pydantic schemas for API requests/responses"""

from datetime import datetime
from uuid import UUID
from typing import Optional, List
from pydantic import Field
from sqlmodel import SQLModel


class TaskCreate(SQLModel):
    """Schema for creating a new task"""
    
    title: str = Field(min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=5000)
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    due_date: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)


class TaskUpdate(SQLModel):
    """Schema for updating a task - all fields optional for partial updates"""
    
    title: Optional[str] = Field(default=None, min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=5000)
    completed: Optional[bool] = None
    priority: Optional[str] = Field(default=None, pattern="^(low|medium|high)$")
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = None


class TaskResponse(SQLModel):
    """Schema for task API responses"""
    
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str]
    completed: bool
    priority: str
    due_date: Optional[datetime]
    tags: List[str]
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime]
    
    class Config:
        from_attributes = True
