"""Tests for database health check integration - TDD RED phase"""

import pytest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient


def test_health_endpoint_checks_database_connection(client: TestClient):
    """Test that health endpoint includes database status"""
    response = client.get("/api/v1/health")
    data = response.json()
    
    # Should have database field (will be added)
    assert "database" in data
    assert data["database"] in ["connected", "disconnected", "error"]


@pytest.mark.asyncio
async def test_health_endpoint_returns_connected_when_db_ok():
    """Test that health returns 'connected' when database is healthy"""
    from app.main import app
    from httpx import AsyncClient
    
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/v1/health")
    
    data = response.json()
    # When DB is reachable, status should be connected
    # This will pass once we add DB check to health endpoint
    assert data.get("database") == "connected"


@pytest.mark.asyncio
async def test_health_endpoint_returns_error_when_db_fails():
    """Test that health returns error status when database fails"""
    from app.main import app
    from httpx import AsyncClient
    
    # Mock database connection to fail
    with patch("app.database.engine.connect", side_effect=Exception("DB Error")):
        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get("/api/v1/health")
        
        # Should still return 200 but with database error status
        assert response.status_code == 200
        data = response.json()
        assert data.get("database") in ["disconnected", "error"]
