"""Tests for POST /tasks endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestCreateTask:
    """Tests for creating tasks via API"""
    
    def test_create_task_with_valid_data(self, client: TestClient):
        """Test creating a task with valid data"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={
                "title": "Buy groceries",
                "description": "Milk and eggs",
                "priority": "high"
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Buy groceries"
        assert data["description"] == "Milk and eggs"
        assert data["priority"] == "high"
        assert "id" in data
        assert data["user_id"] == user_id
    
    def test_create_task_with_minimal_data(self, client: TestClient):
        """Test creating a task with only required fields"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Simple task"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Simple task"
        assert data["priority"] == "medium"  # Default
        assert data["completed"] is False  # Default
    
    def test_create_task_returns_timestamps(self, client: TestClient):
        """Test that created task has timestamps"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task with timestamps"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data
        assert data["completed_at"] is None
    
    def test_create_task_with_all_fields(self, client: TestClient):
        """Test creating task with all optional fields"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={
                "title": "Complete task",
                "description": "Full details",
                "priority": "low",
                "due_date": "2025-01-30T10:00:00Z",
                "tags": ["work", "urgent"]
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["tags"] == ["work", "urgent"]
        assert data["due_date"] is not None


class TestCreateTaskValidation:
    """Tests for task creation validation"""
    
    def test_create_task_rejects_empty_title(self, client: TestClient):
        """Test that empty title is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": ""},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 422
    
    def test_create_task_rejects_missing_title(self, client: TestClient):
        """Test that missing title is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"description": "No title"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 422
    
    def test_create_task_rejects_invalid_priority(self, client: TestClient):
        """Test that invalid priority is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task", "priority": "invalid"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 422
    
    def test_create_task_rejects_title_too_long(self, client: TestClient):
        """Test that title over 500 chars is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "x" * 501},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 422


class TestCreateTaskAuth:
    """Tests for authentication on create endpoint"""
    
    def test_create_task_requires_authentication(self, client: TestClient):
        """Test that authentication is required"""
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task"}
        )
        
        # FastAPI HTTPBearer returns 403 when no credentials provided
        assert response.status_code == 403
    
    def test_create_task_rejects_invalid_token(self, client: TestClient):
        """Test that invalid token is rejected"""
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task"},
            headers={"Authorization": "Bearer invalid.token.here"}
        )
        
        assert response.status_code == 401
    
    def test_create_task_rejects_missing_bearer(self, client: TestClient):
        """Test that non-Bearer auth is rejected"""
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task"},
            headers={"Authorization": "Basic sometoken"}
        )
        
        assert response.status_code == 403
