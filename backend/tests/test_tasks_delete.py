"""Tests for DELETE /tasks/{id} endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestDeleteTask:
    """Tests for deleting tasks"""
    
    def test_delete_task(self, client: TestClient):
        """Test deleting a task"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "To delete"},
            headers=headers
        )
        task_id = create_response.json()["id"]
        
        # Delete it
        response = client.delete(
            f"/api/v1/tasks/{task_id}",
            headers=headers
        )
        
        assert response.status_code == 204
        
        # Verify it's gone
        get_response = client.get(
            f"/api/v1/tasks/{task_id}",
            headers=headers
        )
        assert get_response.status_code == 404
    
    def test_delete_task_removes_from_list(self, client: TestClient):
        """Test deleted task doesn't appear in list"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create tasks
        client.post("/api/v1/tasks", json={"title": "Task 1"}, headers=headers)
        response2 = client.post("/api/v1/tasks", json={"title": "Task 2"}, headers=headers)
        task2_id = response2.json()["id"]
        
        # Delete task 2
        client.delete(f"/api/v1/tasks/{task2_id}", headers=headers)
        
        # List tasks
        list_response = client.get("/api/v1/tasks", headers=headers)
        tasks = list_response.json()
        
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Task 1"
    
    def test_delete_task_returns_404_if_not_found(self, client: TestClient):
        """Test deleting non-existent task"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.delete(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 404
    
    def test_delete_task_returns_403_for_other_user(self, client: TestClient):
        """Test user cannot delete another user's task"""
        user1_id = "123e4567-e89b-12d3-a456-426614174000"
        user2_id = "987fcdeb-51a2-43f1-b456-426614174999"
        
        token1 = create_access_token(user1_id)
        token2 = create_access_token(user2_id)
        
        # User 1 creates task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "User 1 task"},
            headers={"Authorization": f"Bearer {token1}"}
        )
        task_id = create_response.json()["id"]
        
        # User 2 tries to delete
        response = client.delete(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token2}"}
        )
        
        assert response.status_code == 403


class TestDeleteTaskAuth:
    """Tests for authentication on delete endpoint"""
    
    def test_delete_requires_authentication(self, client: TestClient):
        """Test that authentication is required"""
        response = client.delete("/api/v1/tasks/00000000-0000-0000-0000-000000000000")
        
        assert response.status_code == 403
    
    def test_delete_rejects_invalid_token(self, client: TestClient):
        """Test that invalid token is rejected"""
        response = client.delete(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            headers={"Authorization": "Bearer invalid.token"}
        )
        
        assert response.status_code == 401
