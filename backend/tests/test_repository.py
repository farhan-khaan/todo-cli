"""Tests for task repository - TDD RED phase"""

import pytest
from uuid import UUID, uuid4
from datetime import datetime

from app.repositories.task_repository import TaskRepository
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


@pytest.mark.asyncio
class TestTaskRepositoryCreate:
    """Tests for creating tasks"""
    
    async def test_create_task(self, test_session):
        """Test creating a task"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        task_data = TaskCreate(
            title="Buy groceries",
            description="Milk and eggs",
            priority="high"
        )
        
        task = await repo.create(user_id=user_id, task_data=task_data)
        
        assert task is not None
        assert task.title == "Buy groceries"
        assert task.description == "Milk and eggs"
        assert task.priority == "high"
        assert task.user_id == user_id
        assert task.id is not None
        assert isinstance(task.id, UUID)
    
    async def test_created_task_has_timestamps(self, test_session):
        """Test that created task has timestamps"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        task_data = TaskCreate(title="Test task")
        task = await repo.create(user_id=user_id, task_data=task_data)
        
        assert task.created_at is not None
        assert task.updated_at is not None
        assert isinstance(task.created_at, datetime)
    
    async def test_created_task_defaults(self, test_session):
        """Test task default values"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        task_data = TaskCreate(title="Test task")
        task = await repo.create(user_id=user_id, task_data=task_data)
        
        assert task.completed is False
        assert task.priority == "medium"
        assert task.completed_at is None
        assert task.deleted_at is None


@pytest.mark.asyncio
class TestTaskRepositoryGet:
    """Tests for retrieving tasks"""
    
    async def test_get_by_id_returns_task(self, test_session):
        """Test getting task by ID"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        # Create a task
        task_data = TaskCreate(title="Test task")
        created_task = await repo.create(user_id=user_id, task_data=task_data)
        
        # Get it back
        retrieved_task = await repo.get_by_id(created_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == created_task.id
        assert retrieved_task.title == "Test task"
    
    async def test_get_by_id_returns_none_if_not_found(self, test_session):
        """Test that non-existent ID returns None"""
        repo = TaskRepository(test_session)
        non_existent_id = uuid4()
        
        task = await repo.get_by_id(non_existent_id)
        
        assert task is None
    
    async def test_get_by_user_returns_user_tasks(self, test_session):
        """Test getting all tasks for a user"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        # Create multiple tasks
        await repo.create(user_id=user_id, task_data=TaskCreate(title="Task 1"))
        await repo.create(user_id=user_id, task_data=TaskCreate(title="Task 2"))
        await repo.create(user_id=user_id, task_data=TaskCreate(title="Task 3"))
        
        # Get all tasks
        tasks = await repo.get_by_user(user_id)
        
        assert len(tasks) == 3
        assert all(task.user_id == user_id for task in tasks)
    
    async def test_get_by_user_excludes_other_users(self, test_session):
        """Test that user only sees their own tasks"""
        repo = TaskRepository(test_session)
        user1_id = uuid4()
        user2_id = uuid4()
        
        # Create tasks for different users
        await repo.create(user_id=user1_id, task_data=TaskCreate(title="User 1 Task"))
        await repo.create(user_id=user2_id, task_data=TaskCreate(title="User 2 Task"))
        
        # Get tasks for user 1
        user1_tasks = await repo.get_by_user(user1_id)
        
        assert len(user1_tasks) == 1
        assert user1_tasks[0].title == "User 1 Task"
    
    async def test_get_by_user_returns_empty_list_if_no_tasks(self, test_session):
        """Test empty list for user with no tasks"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        tasks = await repo.get_by_user(user_id)
        
        assert tasks == []


@pytest.mark.asyncio
class TestTaskRepositoryUpdate:
    """Tests for updating tasks"""
    
    async def test_update_task(self, test_session):
        """Test updating a task"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        # Create task
        task = await repo.create(user_id=user_id, task_data=TaskCreate(title="Original"))
        
        # Update it
        update_data = TaskUpdate(title="Updated", completed=True)
        updated_task = await repo.update(task.id, update_data)
        
        assert updated_task.title == "Updated"
        assert updated_task.completed is True
    
    async def test_update_sets_completed_at(self, test_session):
        """Test that marking as completed sets completed_at"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        task = await repo.create(user_id=user_id, task_data=TaskCreate(title="Task"))
        
        update_data = TaskUpdate(completed=True)
        updated_task = await repo.update(task.id, update_data)
        
        assert updated_task.completed_at is not None
        assert isinstance(updated_task.completed_at, datetime)
    
    async def test_update_partial_fields(self, test_session):
        """Test updating only some fields"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        task = await repo.create(
            user_id=user_id,
            task_data=TaskCreate(title="Original", description="Original desc")
        )
        
        # Update only title
        update_data = TaskUpdate(title="New title")
        updated_task = await repo.update(task.id, update_data)
        
        assert updated_task.title == "New title"
        assert updated_task.description == "Original desc"  # Unchanged
    
    async def test_update_returns_none_if_not_found(self, test_session):
        """Test updating non-existent task returns None"""
        repo = TaskRepository(test_session)
        non_existent_id = uuid4()
        
        update_data = TaskUpdate(title="New")
        result = await repo.update(non_existent_id, update_data)
        
        assert result is None


@pytest.mark.asyncio
class TestTaskRepositoryDelete:
    """Tests for deleting tasks"""
    
    async def test_delete_task(self, test_session):
        """Test deleting a task"""
        repo = TaskRepository(test_session)
        user_id = uuid4()
        
        # Create task
        task = await repo.create(user_id=user_id, task_data=TaskCreate(title="To delete"))
        
        # Delete it
        result = await repo.delete(task.id)
        
        assert result is True
        
        # Verify it's gone
        deleted_task = await repo.get_by_id(task.id)
        assert deleted_task is None
    
    async def test_delete_returns_false_if_not_found(self, test_session):
        """Test deleting non-existent task returns False"""
        repo = TaskRepository(test_session)
        non_existent_id = uuid4()
        
        result = await repo.delete(non_existent_id)
        
        assert result is False
