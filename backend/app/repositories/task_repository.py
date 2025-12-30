"""Task repository for database operations"""

from typing import List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


class TaskRepository:
    """Repository for task CRUD operations"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create(self, user_id: UUID, task_data: TaskCreate) -> Task:
        """
        Create a new task.
        
        Args:
            user_id: The user's ID
            task_data: Task creation data
            
        Returns:
            Created task
        """
        task = Task(
            user_id=user_id,
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            due_date=task_data.due_date,
            tags=task_data.tags,
            completed=False,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        
        return task
    
    async def get_by_id(self, task_id: UUID) -> Optional[Task]:
        """
        Get a task by ID.
        
        Args:
            task_id: The task's ID
            
        Returns:
            Task if found, None otherwise
        """
        result = await self.session.execute(
            select(Task).where(Task.id == task_id)
        )
        return result.scalar_one_or_none()
    
    async def get_by_user(self, user_id: UUID) -> List[Task]:
        """
        Get all tasks for a user.
        
        Args:
            user_id: The user's ID
            
        Returns:
            List of tasks
        """
        result = await self.session.execute(
            select(Task)
            .where(Task.user_id == user_id)
            .where(Task.deleted_at.is_(None))
            .order_by(Task.created_at.desc())
        )
        return list(result.scalars().all())
    
    async def update(self, task_id: UUID, task_data: TaskUpdate) -> Optional[Task]:
        """
        Update a task.
        
        Args:
            task_id: The task's ID
            task_data: Update data (only provided fields will be updated)
            
        Returns:
            Updated task if found, None otherwise
        """
        # Get existing task
        task = await self.get_by_id(task_id)
        if not task:
            return None
        
        # Update only provided fields
        update_dict = task_data.model_dump(exclude_unset=True)
        
        for field, value in update_dict.items():
            setattr(task, field, value)
        
        # Handle completed_at timestamp
        if "completed" in update_dict:
            if update_dict["completed"]:
                task.completed_at = datetime.utcnow()
            else:
                task.completed_at = None
        
        # Update updated_at timestamp
        task.updated_at = datetime.utcnow()
        
        await self.session.commit()
        await self.session.refresh(task)
        
        return task
    
    async def delete(self, task_id: UUID) -> bool:
        """
        Delete a task (hard delete).
        
        Args:
            task_id: The task's ID
            
        Returns:
            True if deleted, False if not found
        """
        result = await self.session.execute(
            delete(Task).where(Task.id == task_id)
        )
        await self.session.commit()
        
        return result.rowcount > 0
