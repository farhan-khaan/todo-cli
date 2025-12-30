"""Tests for PATCH /tasks/{id} endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token


class TestUpdateTask:
    """Tests for updating tasks"""
    
    def test_update_task_title(self, client: TestClient):
        """Test updating task title"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Original title"},
            headers=headers
        )
        task_id = create_response.json()["id"]
        
        # Update title
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"title": "Updated title"},
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated title"
    
    def test_update_task_mark_completed(self, client: TestClient):
        """Test marking task as completed"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Task"},
            headers=headers
        )
        task_id = create_response.json()["id"]
        
        # Mark completed
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"completed": True},
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["completed"] is True
        assert data["completed_at"] is not None
    
    def test_update_task_partial_update(self, client: TestClient):
        """Test partial update (only some fields)"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Original", "description": "Original desc", "priority": "low"},
            headers=headers
        )
        task_id = create_response.json()["id"]
        
        # Update only priority
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"priority": "high"},
            headers=headers
        )
        
        data = response.json()
        assert data["priority"] == "high"
        assert data["title"] == "Original"  # Unchanged
        assert data["description"] == "Original desc"  # Unchanged
    
    def test_update_task_returns_404_if_not_found(self, client: TestClient):
        """Test updating non-existent task"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        response = client.patch(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            json={"title": "Updated"},
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 404
    
    def test_update_task_returns_403_for_other_user(self, client: TestClient):
        """Test user cannot update another user's task"""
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
        
        # User 2 tries to update
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"title": "Hacked"},
            headers={"Authorization": f"Bearer {token2}"}
        )
        
        assert response.status_code == 403
    
    def test_update_task_validates_input(self, client: TestClient):
        """Test validation on update"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create task
        create_response = client.post(
            "/api/v1/tasks",
            json={"title": "Task"},
            headers=headers
        )
        task_id = create_response.json()["id"]
        
        # Invalid priority
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"priority": "invalid"},
            headers=headers
        )
        
        assert response.status_code == 422


class TestUpdateTaskAuth:
    """Tests for authentication on update endpoint"""
    
    def test_update_requires_authentication(self, client: TestClient):
        """Test that authentication is required"""
        response = client.patch(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            json={"title": "Updated"}
        )
        
        assert response.status_code == 403
    
    def test_update_rejects_invalid_token(self, client: TestClient):
        """Test that invalid token is rejected"""
        response = client.patch(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            json={"title": "Updated"},
            headers={"Authorization": "Bearer invalid.token"}
        )
        
        assert response.status_code == 401
