"""Task database model using SQLModel"""

from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional, List
from sqlmodel import Field, SQLModel, Column, JSON


class TaskBase(SQLModel):
    """Shared properties for Task - base schema"""
    
    title: str = Field(min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=5000)
    completed: bool = Field(default=False)
    priority: str = Field(default="medium", regex="^(low|medium|high)$")
    due_date: Optional[datetime] = Field(default=None)
    tags: List[str] = Field(default_factory=list, sa_column=Column(JSON))


class Task(TaskBase, table=True):
    """Task database model with all fields"""
    
    __tablename__ = "task"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)
    deleted_at: Optional[datetime] = Field(default=None)
