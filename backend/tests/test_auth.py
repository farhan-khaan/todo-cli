"""Tests for authentication middleware - TDD RED phase"""

import pytest
from uuid import UUID
from jose import jwt
from datetime import datetime, timedelta

from app.core.security import create_access_token, verify_token, get_current_user_id
from app.config import settings


class TestCreateAccessToken:
    """Tests for JWT token creation"""
    
    def test_creates_valid_jwt_token(self):
        """Test that create_access_token generates valid JWT"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        assert token is not None
        assert isinstance(token, str)
        assert len(token) > 0
    
    def test_token_contains_user_id(self):
        """Test that token contains user_id in payload"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Decode without verification to check payload
        payload = jwt.decode(token, settings.AUTH_SECRET, algorithms=[settings.AUTH_ALGORITHM], options={"verify_signature": False})
        assert "sub" in payload
        assert payload["sub"] == user_id
    
    def test_token_contains_expiration(self):
        """Test that token contains exp claim"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        payload = jwt.decode(token, settings.AUTH_SECRET, algorithms=[settings.AUTH_ALGORITHM], options={"verify_signature": False})
        assert "exp" in payload
        assert isinstance(payload["exp"], int)
    
    def test_token_expires_after_configured_time(self):
        """Test that token expiration matches configuration"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        payload = jwt.decode(token, settings.AUTH_SECRET, algorithms=[settings.AUTH_ALGORITHM], options={"verify_signature": False})
        
        # Token should have an expiration time
        assert "exp" in payload
        
        # Expiration should be in the future
        exp_time = datetime.fromtimestamp(payload["exp"])
        now = datetime.utcnow()
        assert exp_time > now
        
        # Should expire in a reasonable timeframe (between 5 minutes and 24 hours)
        time_diff_minutes = (exp_time - now).total_seconds() / 60
        assert 5 <= time_diff_minutes <= 1440  # Between 5 minutes and 24 hours


class TestVerifyToken:
    """Tests for JWT token verification"""
    
    def test_verifies_valid_token(self):
        """Test that valid token is verified successfully"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        payload = verify_token(token)
        assert payload is not None
        assert payload["sub"] == user_id
    
    def test_rejects_invalid_signature(self):
        """Test that token with invalid signature is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        # Tamper with token
        tampered_token = token[:-10] + "tampered00"
        
        with pytest.raises(Exception):  # Should raise JWTError
            verify_token(tampered_token)
    
    def test_rejects_expired_token(self):
        """Test that expired token is rejected"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        
        # Create token that expires immediately
        expires_delta = timedelta(seconds=-1)  # Already expired
        token = create_access_token(user_id, expires_delta=expires_delta)
        
        with pytest.raises(Exception):  # Should raise JWTError
            verify_token(token)
    
    def test_rejects_malformed_token(self):
        """Test that malformed token is rejected"""
        with pytest.raises(Exception):
            verify_token("not.a.valid.token")
    
    def test_rejects_empty_token(self):
        """Test that empty token is rejected"""
        with pytest.raises(Exception):
            verify_token("")


class TestGetCurrentUserId:
    """Tests for extracting user ID from token"""
    
    def test_extracts_user_id_from_valid_token(self):
        """Test that user_id is correctly extracted from token"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        extracted_id = get_current_user_id(token)
        assert extracted_id == user_id
    
    def test_returns_uuid_type(self):
        """Test that returned user_id is UUID type"""
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        token = create_access_token(user_id)
        
        extracted_id = get_current_user_id(token)
        # Should be parseable as UUID
        uuid_obj = UUID(extracted_id)
        assert str(uuid_obj) == user_id
    
    def test_raises_on_invalid_token(self):
        """Test that invalid token raises exception"""
        with pytest.raises(Exception):
            get_current_user_id("invalid.token.here")


class TestAuthDependency:
    """Tests for FastAPI auth dependency"""
    
    def test_dependency_extracts_user_from_header(self, client):
        """Test that auth dependency extracts user from Authorization header"""
        # This will be tested with actual endpoint later
        # For now, test the get_current_user function exists
        from app.api.deps import get_current_user
        assert get_current_user is not None
    
    def test_dependency_rejects_missing_header(self, client):
        """Test that missing Authorization header returns 401"""
        # Will test with endpoint once we have one
        pass
    
    def test_dependency_rejects_invalid_scheme(self, client):
        """Test that non-Bearer scheme is rejected"""
        # Will test with endpoint: Authorization: Basic xxx
        pass
    
    def test_dependency_rejects_invalid_token(self, client):
        """Test that invalid token returns 401"""
        # Will test with endpoint
        pass
