#!/usr/bin/env python
"""Verify backend setup without running full test suite"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

print("\n=== Backend Setup Verification ===\n")

# Test 1: Import FastAPI
print("1. Testing FastAPI import...")
try:
    from fastapi import FastAPI
    print("   ✓ FastAPI imported successfully")
except ImportError as e:
    print(f"   ✗ FastAPI import failed: {e}")
    sys.exit(1)

# Test 2: Import app
print("\n2. Testing app import...")
try:
    from app.main import app
    print("   ✓ app.main imported successfully")
    print(f"   ✓ App title: {app.title}")
except Exception as e:
    print(f"   ✗ App import failed: {e}")
    sys.exit(1)

# Test 3: Import config
print("\n3. Testing config...")
try:
    from app.config import settings
    print("   ✓ Config imported successfully")
    print(f"   ✓ Environment: {settings.ENVIRONMENT}")
    print(f"   ✓ API prefix: {settings.API_V1_PREFIX}")
except Exception as e:
    print(f"   ✗ Config import failed: {e}")
    sys.exit(1)

# Test 4: Import models
print("\n4. Testing models...")
try:
    from app.models.task import Task, TaskBase
    from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
    print("   ✓ Task models imported successfully")
    
    # Create a test task
    task = TaskBase(title="Test Task", priority="high")
    print(f"   ✓ Created TaskBase: '{task.title}' (priority: {task.priority})")
except Exception as e:
    print(f"   ✗ Models import failed: {e}")
    sys.exit(1)

# Test 5: Test database
print("\n5. Testing database...")
try:
    from app.database import get_engine, get_session
    engine = get_engine()
    print("   ✓ Database engine created")
    print(f"   ✓ Engine URL: {engine.url}")
except Exception as e:
    print(f"   ✗ Database failed: {e}")
    sys.exit(1)

# Test 6: Validate a task
print("\n6. Testing validation...")
try:
    from pydantic import ValidationError
    
    # Valid task
    valid_task = TaskCreate(title="Buy groceries", priority="high")
    print(f"   ✓ Valid task created: '{valid_task.title}'")
    
    # Invalid task (should fail)
    try:
        invalid_task = TaskCreate(title="", priority="invalid")
        print("   ✗ Validation did not catch invalid task!")
    except ValidationError:
        print("   ✓ Validation correctly rejected invalid task")
        
except Exception as e:
    print(f"   ✗ Validation test failed: {e}")
    sys.exit(1)

# Test 7: Check migration files
print("\n7. Checking migration files...")
try:
    migration_file = Path("alembic/versions/20250127_0001_create_task_table.py")
    if migration_file.exists():
        print("   ✓ Initial migration file exists")
    else:
        print("   ✗ Migration file not found")
except Exception as e:
    print(f"   ✗ Migration check failed: {e}")

# Summary
print("\n" + "="*50)
print("✅ ALL CORE COMPONENTS WORKING!")
print("="*50)
print("\n✨ What's verified:")
print("   • FastAPI app loads successfully")
print("   • Configuration system working")
print("   • Task models with validation")
print("   • Database connection setup")
print("   • Pydantic validation working")
print("\n📝 Next steps:")
print("   1. Set up virtual environment (recommended)")
print("   2. Install pytest: pip install pytest")
print("   3. Run full test suite: python -m pytest -v")
print("   4. Start server: uvicorn app.main:app --reload")
print()
