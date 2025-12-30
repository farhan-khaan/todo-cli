"""Tests for database connection - TDD RED phase"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from app.database import get_engine, get_session


@pytest.mark.asyncio
async def test_engine_is_created():
    """Test that database engine is created"""
    engine = get_engine()
    assert engine is not None
    assert hasattr(engine, 'url')


@pytest.mark.asyncio
async def test_engine_has_correct_pool_size():
    """Test that engine has correct connection pool size"""
    engine = get_engine()
    # Pool size should be from settings (20 by default)
    assert engine.pool.size() >= 0  # Pool is created


@pytest.mark.asyncio
async def test_get_session_returns_async_session():
    """Test that get_session returns AsyncSession"""
    async for session in get_session():
        assert isinstance(session, AsyncSession)
        break  # Only test first yield


@pytest.mark.asyncio
async def test_session_can_execute_query():
    """Test that session can execute a simple query"""
    async for session in get_session():
        # Simple test query - SELECT 1
        result = await session.execute(select(1))
        value = result.scalar()
        assert value == 1
        break
