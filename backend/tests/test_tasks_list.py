"""Tests for GET /tasks endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestListTasks:
    """Tests for listing tasks"""
    
    def test_list_tasks_returns_empty_array(self, client: TestClient):
        """Test listing tasks when user has none"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_list_tasks_returns_users_tasks(self, client: TestClient):
        """Test that user sees their own tasks"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Create some tasks
        for i in range(3):
            client.post(
                "/api/v1/tasks",
                json={"title": f"Task {i+1}"},
                headers={"Authorization": f"Bearer {token}"}
            )
        
        # List tasks
        response = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        assert all("title" in task for task in data)
    
    def test_list_tasks_ordered_by_created_at_desc(self, client: TestClient):
        """Test that tasks are ordered newest first"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Create tasks
        client.post("/api/v1/tasks", json={"title": "First"}, headers={"Authorization": f"Bearer {token}"})
        client.post("/api/v1/tasks", json={"title": "Second"}, headers={"Authorization": f"Bearer {token}"})
        client.post("/api/v1/tasks", json={"title": "Third"}, headers={"Authorization": f"Bearer {token}"})
        
        # List tasks
        response = client.get("/api/v1/tasks", headers={"Authorization": f"Bearer {token}"})
        
        data = response.json()
        # Should be newest first
        assert data[0]["title"] == "Third"
        assert data[1]["title"] == "Second"
        assert data[2]["title"] == "First"
    
    def test_list_tasks_excludes_other_users(self, client: TestClient):
        """Test that users only see their own tasks"""
        user1_id = "123e4567-e89b-12d3-a456-426614174000"
        user2_id = "987fcdeb-51a2-43f1-b456-426614174999"
        
        token1 = create_access_token(user1_id)
        token2 = create_access_token(user2_id)
        
        # User 1 creates tasks
        client.post("/api/v1/tasks", json={"title": "User 1 Task"}, headers={"Authorization": f"Bearer {token1}"})
        
        # User 2 creates tasks
        client.post("/api/v1/tasks", json={"title": "User 2 Task"}, headers={"Authorization": f"Bearer {token2}"})
        
        # User 1 lists tasks - should only see their own
        response = client.get("/api/v1/tasks", headers={"Authorization": f"Bearer {token1}"})
        
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "User 1 Task"
    
    def test_list_tasks_includes_all_fields(self, client: TestClient):
        """Test that response includes all task fields"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Create a task
        client.post(
            "/api/v1/tasks",
            json={
                "title": "Complete task",
                "description": "Full details",
                "priority": "high",
                "tags": ["test"]
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        
        # List tasks
        response = client.get("/api/v1/tasks", headers={"Authorization": f"Bearer {token}"})
        
        data = response.json()
        task = data[0]
        
        # Check all fields present
        assert "id" in task
        assert "user_id" in task
        assert "title" in task
        assert "description" in task
        assert "completed" in task
        assert "priority" in task
        assert "tags" in task
        assert "created_at" in task
        assert "updated_at" in task


class TestListTasksAuth:
    """Tests for authentication on list endpoint"""
    
    def test_list_tasks_requires_authentication(self, client: TestClient):
        """Test that authentication is required"""
        response = client.get("/api/v1/tasks")
        
        # HTTPBearer returns 403 when no credentials
        assert response.status_code == 403
    
    def test_list_tasks_rejects_invalid_token(self, client: TestClient):
        """Test that invalid token is rejected"""
        response = client.get(
            "/api/v1/tasks",
            headers={"Authorization": "Bearer invalid.token.here"}
        )
        
        assert response.status_code == 401
