"""Tests for configuration - TDD RED phase"""

import pytest
from pydantic import ValidationError

from app.config import Settings


def test_settings_requires_database_url():
    """Test that Settings requires DATABASE_URL"""
    with pytest.raises(ValidationError) as exc_info:
        Settings(
            AUTH_SECRET="test-secret"
        )
    assert "DATABASE_URL" in str(exc_info.value)


def test_settings_requires_auth_secret():
    """Test that Settings requires AUTH_SECRET"""
    with pytest.raises(ValidationError) as exc_info:
        Settings(
            DATABASE_URL="postgresql://localhost/test"
        )
    assert "AUTH_SECRET" in str(exc_info.value)


def test_settings_parses_cors_origins():
    """Test that CORS_ORIGINS are parsed from comma-separated string"""
    settings = Settings(
        DATABASE_URL="postgresql://localhost/test",
        AUTH_SECRET="test-secret",
        CORS_ORIGINS="http://localhost:3000,http://localhost:3001"
    )
    assert settings.CORS_ORIGINS == ["http://localhost:3000", "http://localhost:3001"]


def test_settings_default_values():
    """Test that Settings has correct default values"""
    settings = Settings(
        DATABASE_URL="postgresql://localhost/test",
        AUTH_SECRET="test-secret"
    )
    assert settings.DATABASE_POOL_SIZE == 20
    assert settings.AUTH_ALGORITHM == "HS256"
    assert settings.API_V1_PREFIX == "/api/v1"
    assert settings.ENVIRONMENT == "development"
    assert settings.DEBUG is False


def test_settings_is_production_property():
    """Test is_production property"""
    settings_dev = Settings(
        DATABASE_URL="postgresql://localhost/test",
        AUTH_SECRET="test-secret",
        ENVIRONMENT="development"
    )
    assert settings_dev.is_production is False
    
    settings_prod = Settings(
        DATABASE_URL="postgresql://localhost/test",
        AUTH_SECRET="test-secret",
        ENVIRONMENT="production"
    )
    assert settings_prod.is_production is True
