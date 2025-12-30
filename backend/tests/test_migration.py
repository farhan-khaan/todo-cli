"""Tests for database migrations - TDD approach"""

import pytest
from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import AsyncSession


@pytest.mark.asyncio
async def test_task_table_exists(test_session: AsyncSession):
    """Test that task table is created by migration"""
    # Check if task table exists
    result = await test_session.execute(
        text("SELECT name FROM sqlite_master WHERE type='table' AND name='task'")
    )
    tables = result.fetchall()
    assert len(tables) == 1, "Task table should exist"


@pytest.mark.asyncio
async def test_task_table_has_correct_columns(test_session: AsyncSession):
    """Test that task table has all required columns"""
    # Get table info
    result = await test_session.execute(text("PRAGMA table_info(task)"))
    columns = {row[1]: row[2] for row in result.fetchall()}
    
    # Check required columns
    required_columns = [
        'id',
        'user_id',
        'title',
        'description',
        'completed',
        'priority',
        'due_date',
        'tags',
        'created_at',
        'updated_at',
        'completed_at',
        'deleted_at'
    ]
    
    for col in required_columns:
        assert col in columns, f"Column {col} should exist"


@pytest.mark.asyncio
async def test_task_table_has_primary_key(test_session: AsyncSession):
    """Test that task table has primary key on id"""
    result = await test_session.execute(text("PRAGMA table_info(task)"))
    columns = result.fetchall()
    
    # Find id column and check it's primary key
    id_column = [col for col in columns if col[1] == 'id'][0]
    assert id_column[5] == 1, "id should be primary key"  # pk column is index 5


@pytest.mark.asyncio
async def test_can_insert_task(test_session: AsyncSession):
    """Test that we can insert a task into the table"""
    from uuid import uuid4
    from datetime import datetime
    
    task_id = str(uuid4())
    user_id = str(uuid4())
    
    await test_session.execute(
        text("""
            INSERT INTO task (id, user_id, title, completed, priority, tags, created_at, updated_at)
            VALUES (:id, :user_id, :title, :completed, :priority, :tags, :created_at, :updated_at)
        """),
        {
            "id": task_id,
            "user_id": user_id,
            "title": "Test Task",
            "completed": False,
            "priority": "medium",
            "tags": "[]",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    )
    await test_session.commit()
    
    # Verify insertion
    result = await test_session.execute(
        text("SELECT title FROM task WHERE id = :id"),
        {"id": task_id}
    )
    row = result.fetchone()
    assert row is not None
    assert row[0] == "Test Task"


@pytest.mark.asyncio
async def test_task_defaults(test_session: AsyncSession):
    """Test that task table has correct default values"""
    from uuid import uuid4
    from datetime import datetime
    
    task_id = str(uuid4())
    user_id = str(uuid4())
    
    # Insert with minimal fields
    await test_session.execute(
        text("""
            INSERT INTO task (id, user_id, title, created_at, updated_at)
            VALUES (:id, :user_id, :title, :created_at, :updated_at)
        """),
        {
            "id": task_id,
            "user_id": user_id,
            "title": "Test Task",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    )
    await test_session.commit()
    
    # Check defaults
    result = await test_session.execute(
        text("SELECT completed, priority FROM task WHERE id = :id"),
        {"id": task_id}
    )
    row = result.fetchone()
    assert row[0] == False or row[0] == 0, "completed should default to false"
    assert row[1] == "medium", "priority should default to medium"
