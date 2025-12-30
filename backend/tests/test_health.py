"""Tests for health check endpoint - TDD RED phase"""

import pytest
from fastapi.testclient import TestClient


def test_health_endpoint_returns_200(client: TestClient):
    """Test that health endpoint returns 200 OK"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200


def test_health_endpoint_returns_status_healthy(client: TestClient):
    """Test that health endpoint returns status 'healthy'"""
    response = client.get("/api/v1/health")
    data = response.json()
    assert data["status"] == "healthy"


def test_health_endpoint_includes_environment(client: TestClient):
    """Test that health endpoint includes environment info"""
    response = client.get("/api/v1/health")
    data = response.json()
    assert "environment" in data
    assert isinstance(data["environment"], str)


def test_health_endpoint_includes_timestamp(client: TestClient):
    """Test that health endpoint includes timestamp"""
    response = client.get("/api/v1/health")
    data = response.json()
    assert "timestamp" in data
    assert isinstance(data["timestamp"], str)


def test_root_endpoint_returns_200(client: TestClient):
    """Test that root endpoint returns 200 OK"""
    response = client.get("/")
    assert response.status_code == 200


def test_root_endpoint_includes_docs_link(client: TestClient):
    """Test that root endpoint includes docs link"""
    response = client.get("/")
    data = response.json()
    assert "docs" in data
    assert data["docs"] == "/api/v1/docs"
