# Implementation Plan: Task CRUD API

**Feature**: Task CRUD API Backend  
**Spec**: specs/features/task-crud.md  
**Created**: 2025-01-27  
**Status**: Planning

## Executive Summary

Building a RESTful Task CRUD API using FastAPI + SQLModel + NeonDB with BetterAuth authentication. The API will serve a Next.js frontend and provide complete task management functionality with proper authorization, validation, and error handling.

**Key Decisions**:
- FastAPI for high-performance async API
- SQLModel for type-safe ORM with Pydantic integration
- NeonDB (PostgreSQL) for reliable cloud database
- BetterAuth JWT for authentication
- Cursor-based pagination for scalability
- Soft delete with cleanup job

## Architecture Overview

### High-Level Architecture

```
┌─────────────────┐
│   Next.js App   │
│  (Frontend)     │
└────────┬────────┘
         │ HTTPS/JSON
         │
┌────────▼────────────────────────────────────────┐
│           FastAPI Backend                       │
│  ┌──────────────────────────────────────────┐  │
│  │         API Routes (v1)                  │  │
│  │  /tasks, /tasks/{id}, /health           │  │
│  └─────────────┬────────────────────────────┘  │
│                │                                │
│  ┌─────────────▼──────────┐  ┌──────────────┐ │
│  │   Auth Middleware      │  │  CORS        │ │
│  │  (BetterAuth JWT)      │  │  Middleware  │ │
│  └─────────────┬──────────┘  └──────────────┘ │
│                │                                │
│  ┌─────────────▼──────────────────────────┐   │
│  │      Service Layer                     │   │
│  │  - Business Logic                      │   │
│  │  - Validation                          │   │
│  │  - Authorization                       │   │
│  └─────────────┬──────────────────────────┘   │
│                │                                │
│  ┌─────────────▼──────────────────────────┐   │
│  │      Repository Layer                  │   │
│  │  - Database Operations (SQLModel)      │   │
│  │  - Query Building                      │   │
│  └─────────────┬──────────────────────────┘   │
└────────────────┼────────────────────────────────┘
                 │
         ┌───────▼────────┐
         │    NeonDB      │
         │  (PostgreSQL)  │
         └────────────────┘
```

### Component Responsibilities

**API Routes Layer**
- Request/response handling
- Input validation (Pydantic)
- OpenAPI documentation
- Error response formatting

**Auth Middleware**
- JWT token validation
- User identity extraction
- 401/403 error handling
- Token refresh logic

**Service Layer**
- Business logic implementation
- Authorization checks (owns_task)
- Data transformation
- Transaction management

**Repository Layer**
- Database CRUD operations
- Query composition
- Connection management
- Transaction handling

## Technology Stack Details

### Backend Framework: FastAPI
**Why FastAPI?**
- Native async/await support for high performance
- Automatic OpenAPI/Swagger documentation
- Pydantic integration for validation
- Type hints for better IDE support
- Active community and ecosystem

**Alternatives Considered**:
- Flask: Lacks native async, older design
- Django REST Framework: Too heavy for this use case
- Express.js: Would require JavaScript, team prefers Python

### ORM: SQLModel
**Why SQLModel?**
- Built on SQLAlchemy + Pydantic
- Type-safe database models
- Same models for DB and API validation
- Async support via SQLAlchemy 2.0
- Excellent for PostgreSQL

**Alternatives Considered**:
- Pure SQLAlchemy: More boilerplate
- Tortoise ORM: Less mature ecosystem
- Raw SQL: Too much manual work

### Database: NeonDB
**Why NeonDB?**
- Serverless PostgreSQL (auto-scaling)
- Built-in connection pooling
- Instant branching for dev/test
- Cost-effective for MVP
- Full PostgreSQL compatibility

**Alternatives Considered**:
- Supabase: More features than needed
- AWS RDS: Higher cost, more management
- PlanetScale: MySQL, team prefers PostgreSQL

### Authentication: BetterAuth
**Why BetterAuth?**
- Modern auth solution
- JWT token-based
- Next.js integration
- Handles token refresh
- User management built-in

**Implementation Notes**:
- Validate JWT signature with shared secret
- Extract user_id from token claims
- Handle token expiry gracefully
- No user table in this service (auth owns users)

## Database Schema

### Task Table

```sql
CREATE TABLE task (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    priority VARCHAR(20) DEFAULT 'medium',
    due_date TIMESTAMP WITH TIME ZONE,
    tags JSONB DEFAULT '[]',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    deleted_at TIMESTAMP WITH TIME ZONE,
    
    -- Indexes for performance
    CONSTRAINT task_priority_check CHECK (priority IN ('low', 'medium', 'high'))
);

CREATE INDEX idx_task_user_id ON task(user_id);
CREATE INDEX idx_task_created_at ON task(created_at DESC);
CREATE INDEX idx_task_due_date ON task(due_date) WHERE due_date IS NOT NULL;
CREATE INDEX idx_task_completed ON task(completed);
CREATE INDEX idx_task_deleted_at ON task(deleted_at) WHERE deleted_at IS NULL;
```

**Rationale**:
- UUID for globally unique IDs (no sequential enumeration)
- user_id indexed for fast filtering by owner
- created_at indexed for pagination and sorting
- Partial index on deleted_at for soft delete queries
- JSONB for tags allows flexible querying
- Timestamps with timezone for correct handling

### SQLModel Definition

```python
from datetime import datetime
from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel, Column, JSON
from typing import Optional

class TaskBase(SQLModel):
    """Shared properties for Task"""
    title: str = Field(max_length=500, min_length=1)
    description: Optional[str] = Field(default=None, max_length=5000)
    completed: bool = Field(default=False)
    priority: str = Field(default="medium", regex="^(low|medium|high)$")
    due_date: Optional[datetime] = None
    tags: list[str] = Field(default_factory=list, sa_column=Column(JSON))

class Task(TaskBase, table=True):
    """Database model"""
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None

class TaskCreate(TaskBase):
    """Schema for creating tasks"""
    pass

class TaskUpdate(SQLModel):
    """Schema for updating tasks (all fields optional)"""
    title: Optional[str] = Field(default=None, max_length=500, min_length=1)
    description: Optional[str] = Field(default=None, max_length=5000)
    completed: Optional[bool] = None
    priority: Optional[str] = Field(default=None, regex="^(low|medium|high)$")
    due_date: Optional[datetime] = None
    tags: Optional[list[str]] = None

class TaskResponse(TaskBase):
    """Schema for API responses"""
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime]
```

## API Contract

### Endpoints Specification

#### 1. Create Task
```
POST /api/v1/tasks
Authorization: Bearer {jwt_token}
Content-Type: application/json

Request:
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "priority": "high",
  "due_date": "2025-01-30T10:00:00Z",
  "tags": ["shopping", "urgent"]
}

Response: 201 Created
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "987fcdeb-51a2-43f1-b456-426614174999",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "priority": "high",
  "due_date": "2025-01-30T10:00:00Z",
  "tags": ["shopping", "urgent"],
  "created_at": "2025-01-27T15:30:00Z",
  "updated_at": "2025-01-27T15:30:00Z",
  "completed_at": null
}

Errors:
- 401: Invalid/missing token
- 422: Validation error (empty title, invalid priority, etc.)
- 500: Database error
```

#### 2. List Tasks
```
GET /api/v1/tasks?limit=20&cursor={cursor}&completed=false&priority=high&search=groceries
Authorization: Bearer {jwt_token}

Response: 200 OK
{
  "tasks": [
    { /* task object */ },
    { /* task object */ }
  ],
  "pagination": {
    "next_cursor": "eyJjcmVhdGVkX2F0IjoiMjAyNS0wMS0yN1QxNTozMDowMFoiLCJpZCI6IjEyM2U0NTY3LWU4OWItMTJkMy1hNDU2LTQyNjYxNDE3NDAwMCJ9",
    "has_more": true,
    "total_count": 156
  }
}

Query Parameters:
- limit: items per page (default: 20, max: 100)
- cursor: pagination cursor (base64 encoded)
- completed: filter by status (true/false)
- priority: filter by priority (low/medium/high)
- search: search in title/description
- sort: sort field (created_at, due_date, priority)
- order: sort order (asc/desc, default: desc)

Errors:
- 401: Invalid/missing token
- 400: Invalid query parameters
```

#### 3. Get Task by ID
```
GET /api/v1/tasks/{task_id}
Authorization: Bearer {jwt_token}

Response: 200 OK
{ /* task object */ }

Errors:
- 401: Invalid/missing token
- 403: Task belongs to different user
- 404: Task not found
```

#### 4. Update Task
```
PATCH /api/v1/tasks/{task_id}
Authorization: Bearer {jwt_token}
Content-Type: application/json

Request:
{
  "completed": true,
  "priority": "low"
}

Response: 200 OK
{
  /* updated task object with completed_at set */
}

Errors:
- 401: Invalid/missing token
- 403: Task belongs to different user
- 404: Task not found
- 422: Validation error
```

#### 5. Delete Task
```
DELETE /api/v1/tasks/{task_id}
Authorization: Bearer {jwt_token}

Response: 204 No Content

Errors:
- 401: Invalid/missing token
- 403: Task belongs to different user
- 404: Task not found
```

#### 6. Health Check
```
GET /api/v1/health

Response: 200 OK
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2025-01-27T15:30:00Z"
}
```

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app initialization
│   ├── config.py               # Settings (Pydantic BaseSettings)
│   ├── database.py             # Database connection & session
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py             # Dependency injection (auth, db)
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── router.py       # API router aggregation
│   │       └── endpoints/
│   │           ├── __init__.py
│   │           ├── tasks.py    # Task CRUD endpoints
│   │           └── health.py   # Health check
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py             # SQLModel Task model
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── task.py             # Pydantic schemas
│   │   ├── pagination.py       # Pagination schemas
│   │   └── error.py            # Error response schemas
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── task_service.py     # Business logic
│   │   └── auth_service.py     # JWT validation
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── task_repository.py  # Database operations
│   │
│   └── core/
│       ├── __init__.py
│       ├── security.py         # Auth utilities
│       ├── exceptions.py       # Custom exceptions
│       └── pagination.py       # Cursor pagination logic
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # pytest fixtures
│   ├── test_tasks.py           # Task endpoint tests
│   ├── test_auth.py            # Authentication tests
│   └── test_pagination.py      # Pagination tests
│
├── alembic/
│   ├── versions/               # Database migrations
│   ├── env.py
│   └── alembic.ini
│
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── Dockerfile
└── README.md
```

## Implementation Strategy

### Phase 1: Foundation (P1 - Core CRUD)
**Goal**: Basic task CRUD with authentication

**Tasks**:
1. Set up FastAPI project structure
2. Configure database connection (NeonDB)
3. Implement Task model (SQLModel)
4. Create database migration (Alembic)
5. Implement auth middleware (JWT validation)
6. Create task repository (basic CRUD)
7. Implement POST /tasks endpoint
8. Implement GET /tasks (no filters/pagination yet)
9. Implement GET /tasks/{id}
10. Write integration tests for P1

**Success Criteria**:
- Can create tasks via API
- Can list and retrieve tasks
- Authentication works correctly
- Tests pass with >95% coverage

### Phase 2: Full CRUD (P2 - Update & Delete)
**Goal**: Complete task lifecycle management

**Tasks**:
1. Implement PATCH /tasks/{id} endpoint
2. Handle partial updates correctly
3. Implement DELETE /tasks/{id} endpoint
4. Add authorization checks (owns_task)
5. Implement completed_at timestamp logic
6. Write tests for update/delete operations
7. Add error handling for edge cases

**Success Criteria**:
- Can update task fields
- Can delete tasks
- Authorization prevents unauthorized access
- Tests cover all edge cases

### Phase 3: Advanced Features (P2 - Filtering & Pagination)
**Goal**: Production-ready querying

**Tasks**:
1. Implement cursor-based pagination
2. Add filtering (completed, priority, date range)
3. Add search functionality (title/description)
4. Add sorting options
5. Optimize database queries (indexes)
6. Add query parameter validation
7. Write tests for all filter combinations

**Success Criteria**:
- Pagination handles large datasets
- Filters work correctly
- Search is case-insensitive
- Query performance <200ms

### Phase 4: Polish (P3 - Optional)
**Goal**: Production hardening

**Tasks**:
1. Implement soft delete
2. Add restore endpoint
3. Create cleanup job for old deleted tasks
4. Add comprehensive logging
5. Add request tracing
6. Performance testing
7. Security audit

**Success Criteria**:
- Soft delete works correctly
- Cleanup job runs successfully
- All logs are structured JSON
- No security vulnerabilities

## Risk Analysis

### Technical Risks

**Risk**: NeonDB connection issues in production
- **Mitigation**: Implement connection pooling, retry logic, circuit breaker
- **Impact**: High (service unavailable)
- **Probability**: Low

**Risk**: BetterAuth JWT validation failures
- **Mitigation**: Comprehensive error handling, clear error messages, token refresh logic
- **Impact**: Medium (users locked out)
- **Probability**: Medium

**Risk**: Slow queries with large datasets
- **Mitigation**: Database indexes, cursor pagination, query optimization
- **Impact**: Medium (poor UX)
- **Probability**: Medium

**Risk**: Concurrent update conflicts
- **Mitigation**: Optimistic locking with updated_at timestamp
- **Impact**: Low (rare conflicts)
- **Probability**: Low

### Security Risks

**Risk**: SQL injection attacks
- **Mitigation**: Use SQLModel parameterized queries, input validation
- **Impact**: Critical
- **Probability**: Low (if using ORM correctly)

**Risk**: Unauthorized access to tasks
- **Mitigation**: Strict authorization checks in service layer, tests for all scenarios
- **Impact**: Critical
- **Probability**: Medium

**Risk**: JWT token theft/replay
- **Mitigation**: Short token expiry, HTTPS only, secure cookie storage
- **Impact**: High
- **Probability**: Low

## Testing Strategy

### Unit Tests
- Model validation (Pydantic schemas)
- Service layer business logic
- Repository layer queries (mocked DB)
- Auth token parsing and validation
- Pagination cursor encoding/decoding

### Integration Tests
- Full API endpoint tests (TestClient)
- Database operations (test DB)
- Authentication flow
- Authorization checks
- Error responses

### Test Coverage Goals
- Overall: >95%
- Critical paths (auth, authorization): 100%
- Edge cases: All covered

### Test Data
- Use factories (pytest-factoryboy)
- Separate test database
- Reset DB between tests
- Mock external services (BetterAuth)

## Configuration Management

### Environment Variables

```bash
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@host/db
DATABASE_POOL_SIZE=20

# Authentication
AUTH_SECRET=your-secret-key
AUTH_ALGORITHM=HS256
AUTH_TOKEN_EXPIRE_MINUTES=30

# API
API_V1_PREFIX=/api/v1
CORS_ORIGINS=http://localhost:3000,https://yourdomain.com

# Environment
ENVIRONMENT=development  # development, staging, production
DEBUG=false

# Logging
LOG_LEVEL=INFO
```

### Configuration Validation
- Use Pydantic BaseSettings for type safety
- Fail fast on startup if required vars missing
- Different configs for dev/test/prod

## Deployment Considerations

### Docker Container
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Health Checks
- `/api/v1/health` endpoint
- Check database connectivity
- Return 503 if unhealthy

### Logging
- Structured JSON logs
- Include request ID for tracing
- Log all errors with context
- Don't log sensitive data (tokens, passwords)

### Monitoring
- Track response times
- Track error rates
- Track database query performance
- Alert on high error rates

## Dependencies

```txt
# Core
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlmodel==0.0.14
asyncpg==0.29.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Database
alembic==1.13.0
psycopg2-binary==2.9.9

# Auth
python-jose[cryptography]==3.3.0
python-multipart==0.0.6

# Utilities
python-dotenv==1.0.0
httpx==0.25.2

# Development
pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
black==23.12.1
ruff==0.1.8
mypy==1.7.1
```

## Next Steps

1. ✅ Spec created: `specs/features/task-crud.md`
2. ✅ Plan created: `specs/features/plan.md`
3. ⏭️ **Next**: Create `specs/features/tasks.md` - Break down into TDD tasks
4. ⏭️ **Then**: Implement Phase 1 using Red-Green-Refactor cycle

---

**ADR Recommendations**:
- ADR-001: Why FastAPI over Flask/Django?
- ADR-002: Cursor-based vs offset pagination
- ADR-003: Soft delete vs hard delete
- ADR-004: Repository pattern vs direct SQLModel usage

