"""Tests for GET /tasks/{id} endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestGetTask:
    """Tests for getting a single task"""
    
    def test_get_task_by_id(self, client: TestClient):
        """Test getting a task by ID"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Create a task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Test task"},
            headers={"Authorization": f"Bearer {token}"}
        )
        task_id = create_response.json()["id"]
        
        # Get the task
        response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Test task"
    
    def test_get_task_returns_404_if_not_found(self, client: TestClient):
        """Test that non-existent task returns 404"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.get(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 404
    
    def test_get_task_returns_403_for_other_users_task(self, client: TestClient):
        """Test that user cannot access another user's task"""
        user1_id = "123e4567-e89b-12d3-a456-426614174000"
        user2_id = "987fcdeb-51a2-43f1-b456-426614174999"
        
        token1 = create_access_token(user1_id)
        token2 = create_access_token(user2_id)
        
        # User 1 creates a task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "User 1 task"},
            headers={"Authorization": f"Bearer {token1}"}
        )
        task_id = create_response.json()["id"]
        
        # User 2 tries to access it
        response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token2}"}
        )
        
        assert response.status_code == 403
    
    def test_get_task_includes_all_fields(self, client: TestClient):
        """Test that response includes all fields"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={
                "title": "Complete task",
                "description": "Details",
                "priority": "high",
                "tags": ["test"]
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        task_id = create_response.json()["id"]
        
        # Get task
        response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        data = response.json()
        assert "id" in data
        assert "user_id" in data
        assert "title" in data
        assert "description" in data
        assert "completed" in data
        assert "priority" in data
        assert "tags" in data
        assert "created_at" in data
        assert "updated_at" in data


class TestGetTaskAuth:
    """Tests for authentication on get endpoint"""
    
    def test_get_task_requires_authentication(self, client: TestClient):
        """Test that authentication is required"""
        response = client.get("/api/v1/tasks/00000000-0000-0000-0000-000000000000")
        
        assert response.status_code == 403
    
    def test_get_task_rejects_invalid_token(self, client: TestClient):
        """Test that invalid token is rejected"""
        response = client.get(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            headers={"Authorization": "Bearer invalid.token"}
        )
        
        assert response.status_code == 401
