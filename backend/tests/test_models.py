"""Tests for Task models - TDD RED phase"""

import pytest
from datetime import datetime
from uuid import UUID
from pydantic import ValidationError

from app.models.task import Task, TaskBase
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse


class TestTaskBase:
    """Tests for TaskBase schema"""
    
    def test_task_base_with_valid_title(self):
        """Test TaskBase accepts valid title"""
        task = TaskBase(title="Buy groceries")
        assert task.title == "Buy groceries"
        assert task.completed is False
        assert task.priority == "medium"
    
    def test_task_base_rejects_empty_title(self):
        """Test TaskBase rejects empty title"""
        with pytest.raises(ValidationError) as exc_info:
            TaskBase(title="")
        assert "title" in str(exc_info.value)
    
    def test_task_base_rejects_title_too_long(self):
        """Test TaskBase rejects title over 500 characters"""
        long_title = "x" * 501
        with pytest.raises(ValidationError) as exc_info:
            TaskBase(title=long_title)
        assert "title" in str(exc_info.value)
    
    def test_task_base_accepts_valid_description(self):
        """Test TaskBase accepts valid description"""
        task = TaskBase(title="Task", description="A detailed description")
        assert task.description == "A detailed description"
    
    def test_task_base_rejects_description_too_long(self):
        """Test TaskBase rejects description over 5000 characters"""
        long_desc = "x" * 5001
        with pytest.raises(ValidationError) as exc_info:
            TaskBase(title="Task", description=long_desc)
        assert "description" in str(exc_info.value)
    
    def test_task_base_validates_priority_enum(self):
        """Test TaskBase validates priority is low/medium/high"""
        # Valid priorities
        for priority in ["low", "medium", "high"]:
            task = TaskBase(title="Task", priority=priority)
            assert task.priority == priority
        
        # Invalid priority
        with pytest.raises(ValidationError) as exc_info:
            TaskBase(title="Task", priority="invalid")
        assert "priority" in str(exc_info.value)
    
    def test_task_base_accepts_tags_list(self):
        """Test TaskBase accepts list of tags"""
        task = TaskBase(title="Task", tags=["urgent", "work"])
        assert task.tags == ["urgent", "work"]
    
    def test_task_base_defaults_to_empty_tags(self):
        """Test TaskBase defaults to empty tags list"""
        task = TaskBase(title="Task")
        assert task.tags == []


class TestTask:
    """Tests for Task database model"""
    
    def test_task_generates_uuid_id(self):
        """Test Task generates UUID for id"""
        task = Task(user_id=UUID("123e4567-e89b-12d3-a456-426614174000"), title="Task")
        assert isinstance(task.id, UUID)
    
    def test_task_sets_timestamps(self):
        """Test Task sets created_at and updated_at"""
        task = Task(user_id=UUID("123e4567-e89b-12d3-a456-426614174000"), title="Task")
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)
    
    def test_task_has_user_id(self):
        """Test Task requires and stores user_id"""
        user_id = UUID("123e4567-e89b-12d3-a456-426614174000")
        task = Task(user_id=user_id, title="Task")
        assert task.user_id == user_id
    
    def test_task_completed_at_initially_none(self):
        """Test Task completed_at is initially None"""
        task = Task(user_id=UUID("123e4567-e89b-12d3-a456-426614174000"), title="Task")
        assert task.completed_at is None
    
    def test_task_deleted_at_initially_none(self):
        """Test Task deleted_at is initially None"""
        task = Task(user_id=UUID("123e4567-e89b-12d3-a456-426614174000"), title="Task")
        assert task.deleted_at is None


class TestTaskCreate:
    """Tests for TaskCreate schema"""
    
    def test_task_create_with_minimal_data(self):
        """Test TaskCreate with only required fields"""
        task = TaskCreate(title="Buy milk")
        assert task.title == "Buy milk"
    
    def test_task_create_with_all_fields(self):
        """Test TaskCreate with all optional fields"""
        task = TaskCreate(
            title="Buy milk",
            description="From the store",
            priority="high",
            due_date=datetime(2025, 1, 30, 10, 0, 0),
            tags=["shopping"]
        )
        assert task.title == "Buy milk"
        assert task.description == "From the store"
        assert task.priority == "high"
        assert task.tags == ["shopping"]
    
    def test_task_create_validates_same_as_base(self):
        """Test TaskCreate has same validation as TaskBase"""
        with pytest.raises(ValidationError):
            TaskCreate(title="")  # Empty title
        
        with pytest.raises(ValidationError):
            TaskCreate(title="Task", priority="invalid")  # Invalid priority


class TestTaskUpdate:
    """Tests for TaskUpdate schema"""
    
    def test_task_update_all_fields_optional(self):
        """Test TaskUpdate allows partial updates (all fields optional)"""
        # Can create with no fields
        task = TaskUpdate()
        assert task.title is None
        assert task.description is None
        assert task.completed is None
    
    def test_task_update_with_single_field(self):
        """Test TaskUpdate with only one field"""
        task = TaskUpdate(title="New title")
        assert task.title == "New title"
        assert task.description is None
    
    def test_task_update_with_multiple_fields(self):
        """Test TaskUpdate with multiple fields"""
        task = TaskUpdate(title="New title", completed=True, priority="low")
        assert task.title == "New title"
        assert task.completed is True
        assert task.priority == "low"
    
    def test_task_update_validates_fields(self):
        """Test TaskUpdate validates field values"""
        # Empty title should fail
        with pytest.raises(ValidationError):
            TaskUpdate(title="")
        
        # Invalid priority should fail
        with pytest.raises(ValidationError):
            TaskUpdate(priority="invalid")
        
        # Title too long should fail
        with pytest.raises(ValidationError):
            TaskUpdate(title="x" * 501)


class TestTaskResponse:
    """Tests for TaskResponse schema"""
    
    def test_task_response_includes_all_fields(self):
        """Test TaskResponse includes all Task fields"""
        task_data = {
            "id": UUID("123e4567-e89b-12d3-a456-426614174000"),
            "user_id": UUID("987fcdeb-51a2-43f1-b456-426614174999"),
            "title": "Task",
            "description": "Description",
            "completed": False,
            "priority": "medium",
            "due_date": None,
            "tags": [],
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "completed_at": None,
        }
        
        response = TaskResponse(**task_data)
        assert response.id == task_data["id"]
        assert response.user_id == task_data["user_id"]
        assert response.title == task_data["title"]
        assert response.created_at == task_data["created_at"]
    
    def test_task_response_serializes_to_dict(self):
        """Test TaskResponse can be serialized to dict"""
        task_data = {
            "id": UUID("123e4567-e89b-12d3-a456-426614174000"),
            "user_id": UUID("987fcdeb-51a2-43f1-b456-426614174999"),
            "title": "Task",
            "description": None,
            "completed": False,
            "priority": "medium",
            "due_date": None,
            "tags": [],
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "completed_at": None,
        }
        
        response = TaskResponse(**task_data)
        data_dict = response.model_dump()
        assert isinstance(data_dict, dict)
        assert data_dict["title"] == "Task"
