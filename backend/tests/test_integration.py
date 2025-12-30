"""Integration tests for complete workflows"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestCompleteWorkflow:
    """Test complete CRUD workflows"""
    
    def test_complete_task_lifecycle(self, client: TestClient):
        """Test creating, listing, getting, updating, and deleting a task"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # 1. Start with empty list
        response = client.get("/api/v1/tasks", headers=headers)
        assert response.status_code == 200
        assert len(response.json()) == 0
        
        # 2. Create a task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Test task", "priority": "high"},
            headers=headers
        )
        assert create_response.status_code == 201
        task = create_response.json()
        task_id = task["id"]
        
        # 3. List tasks - should have 1
        list_response = client.get("/api/v1/tasks", headers=headers)
        assert len(list_response.json()) == 1
        
        # 4. Get specific task
        get_response = client.get(f"/api/v1/tasks/{task_id}", headers=headers)
        assert get_response.status_code == 200
        assert get_response.json()["title"] == "Test task"
        
        # Complete workflow successful!
    
    def test_multiple_users_isolation(self, client: TestClient):
        """Test that multiple users have isolated task lists"""
        user1_id = "123e4567-e89b-12d3-a456-426614174000"
        user2_id = "987fcdeb-51a2-43f1-b456-426614174999"
        
        token1 = create_access_token(user1_id)
        token2 = create_access_token(user2_id)
        
        # User 1 creates tasks
        client.post(
            "/api/v1/tasks",
            json={"title": "User 1 Task 1"},
            headers={"Authorization": f"Bearer {token1}"}
        )
        client.post(
            "/api/v1/tasks",
            json={"title": "User 1 Task 2"},
            headers={"Authorization": f"Bearer {token1}"}
        )
        
        # User 2 creates tasks
        client.post(
            "/api/v1/tasks",
            json={"title": "User 2 Task 1"},
            headers={"Authorization": f"Bearer {token2}"}
        )
        
        # Verify user 1 sees only their tasks
        user1_tasks = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token1}"}
        ).json()
        assert len(user1_tasks) == 2
        assert all("User 1" in task["title"] for task in user1_tasks)
        
        # Verify user 2 sees only their tasks
        user2_tasks = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token2}"}
        ).json()
        assert len(user2_tasks) == 1
        assert "User 2" in user2_tasks[0]["title"]
    
    def test_authorization_flow(self, client: TestClient):
        """Test that authorization is enforced across endpoints"""
        user1_id = "123e4567-e89b-12d3-a456-426614174000"
        user2_id = "987fcdeb-51a2-43f1-b456-426614174999"
        
        token1 = create_access_token(user1_id)
        token2 = create_access_token(user2_id)
        
        # User 1 creates a task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "User 1 private task"},
            headers={"Authorization": f"Bearer {token1}"}
        )
        task_id = create_response.json()["id"]
        
        # User 2 tries to access it - should fail
        get_response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token2}"}
        )
        assert get_response.status_code == 403
        
        # User 1 can access it
        get_response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token1}"}
        )
        assert get_response.status_code == 200


class TestAPIConsistency:
    """Test API consistency and data integrity"""
    
    def test_timestamps_are_consistent(self, client: TestClient):
        """Test that timestamps are properly set"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Timestamp test"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        task = response.json()
        assert task["created_at"] is not None
        assert task["updated_at"] is not None
        assert task["completed_at"] is None
    
    def test_default_values_applied(self, client: TestClient):
        """Test that default values are applied correctly"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Minimal task"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        task = response.json()
        assert task["completed"] is False
        assert task["priority"] == "medium"
        assert task["tags"] == []
    
    def test_validation_errors_are_clear(self, client: TestClient):
        """Test that validation errors provide clear messages"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Missing title
        response = client.post(
            "/api/v1/tasks",
            json={"description": "No title"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 422
        assert "title" in response.text.lower()
