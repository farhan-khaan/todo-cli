"""Pytest configuration and fixtures"""

import pytest
import os
from typing import AsyncGenerator
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from app.main import app
from app.database import get_session

# Use in-memory SQLite for testing
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Create test engine
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    echo=False,
    future=True,
)

# Create test session factory
test_session_factory = sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_test_session() -> AsyncGenerator[AsyncSession, None]:
    """Get test database session"""
    async with test_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


@pytest.fixture
def client():
    """Test client fixture with test database"""
    import asyncio
    from app.main import app as fastapi_app
    from app.database import get_session
    
    # Create tables before each test
    async def setup_db():
        async with test_engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)
    
    asyncio.run(setup_db())
    
    # Override get_session dependency to use test database
    async def override_get_session():
        async for session in get_test_session():
            yield session
    
    fastapi_app.dependency_overrides[get_session] = override_get_session
    
    client = TestClient(fastapi_app)
    yield client
    
    # Clean up - drop tables
    async def teardown_db():
        async with test_engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.drop_all)
    
    asyncio.run(teardown_db())
    fastapi_app.dependency_overrides.clear()


@pytest.fixture
async def test_session() -> AsyncGenerator[AsyncSession, None]:
    """Test database session fixture"""
    # Create tables
    async with test_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    
    # Provide session
    async for session in get_test_session():
        yield session
    
    # Drop tables after test
    async with test_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)


@pytest.fixture
def test_user_id():
    """Mock user ID for testing"""
    return "123e4567-e89b-12d3-a456-426614174000"
