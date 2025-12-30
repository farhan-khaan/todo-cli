# Feature Specification: Task CRUD API

**Feature Branch**: `feature/task-crud-api`  
**Created**: 2025-01-27  
**Status**: In Development  
**Tech Stack**: Next.js + FastAPI + SQLModel + NeonDB + BetterAuth

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create Tasks (Priority: P1)

Users need to create new tasks to track their work. This is the foundational operation for any task management system.

**Why this priority**: Without task creation, there is no system. This is the absolute minimum viable functionality.

**Independent Test**: Can be fully tested by sending POST requests with task data and verifying tasks are persisted to NeonDB. Delivers immediate value - users can start tracking tasks.

**Acceptance Scenarios**:

1. **Given** authenticated user, **When** user creates task with title "Buy groceries", **Then** system returns task with ID and timestamps
2. **Given** authenticated user, **When** user creates task without title, **Then** system returns 422 validation error
3. **Given** authenticated user, **When** user creates task with title and description, **Then** both fields are saved and returned
4. **Given** unauthenticated user, **When** user attempts to create task, **Then** system returns 401 unauthorized
5. **Given** authenticated user, **When** user creates task with due date, **Then** due date is parsed and stored correctly

---

### User Story 2 - Read Tasks (Priority: P1)

Users need to view their tasks to know what needs to be done. Reading is as critical as creating.

**Why this priority**: Users must be able to see tasks they've created. Without this, creation is useless.

**Independent Test**: Can be tested by creating tasks via API and retrieving them. Verifies filtering, pagination, and data integrity.

**Acceptance Scenarios**:

1. **Given** user has tasks, **When** user requests GET /tasks, **Then** system returns all user's tasks with pagination
2. **Given** user has 25 tasks, **When** user requests page 2 with limit 10, **Then** system returns tasks 11-20
3. **Given** user requests GET /tasks/{id}, **When** task exists and belongs to user, **Then** system returns complete task details
4. **Given** user requests GET /tasks/{id}, **When** task belongs to different user, **Then** system returns 403 forbidden
5. **Given** user requests GET /tasks with filter "completed=true", **When** filtering applied, **Then** system returns only completed tasks
6. **Given** user has no tasks, **When** user requests GET /tasks, **Then** system returns empty array with 200 status

---

### User Story 3 - Update Tasks (Priority: P2)

Users need to modify tasks to keep information current (change title, description, status, due date).

**Why this priority**: Essential for real usage but not required for MVP. Users can work around by deleting and recreating.

**Independent Test**: Can be tested by creating a task, updating fields, and verifying changes are persisted.

**Acceptance Scenarios**:

1. **Given** user owns task, **When** user updates task title, **Then** system saves new title and returns updated task
2. **Given** user owns task, **When** user marks task as completed, **Then** system updates status and sets completed_at timestamp
3. **Given** user owns task, **When** user updates multiple fields, **Then** all fields are updated atomically
4. **Given** user attempts to update task, **When** task belongs to different user, **Then** system returns 403 forbidden
5. **Given** user attempts partial update, **When** some fields invalid, **Then** system returns validation errors without updating
6. **Given** user updates task, **When** request includes unknown fields, **Then** unknown fields are ignored

---

### User Story 4 - Delete Tasks (Priority: P2)

Users need to remove tasks that are no longer relevant or were created by mistake.

**Why this priority**: Important for data hygiene but not critical for MVP. Users can leave tasks incomplete.

**Independent Test**: Can be tested by creating tasks, deleting them, and verifying they no longer appear in listings.

**Acceptance Scenarios**:

1. **Given** user owns task, **When** user deletes task, **Then** system removes task and returns 204 no content
2. **Given** user deletes task, **When** task belongs to different user, **Then** system returns 403 forbidden
3. **Given** user deletes task, **When** task doesn't exist, **Then** system returns 404 not found
4. **Given** user deletes task, **When** task is deleted, **Then** task no longer appears in GET /tasks
5. **Given** user deletes task {id}, **When** later requests GET /tasks/{id}, **Then** system returns 404

---

### User Story 5 - Soft Delete & Recovery (Priority: P3)

Users might accidentally delete tasks and need to recover them. Soft delete provides safety net.

**Why this priority**: Nice to have for user experience but not essential for MVP.

**Independent Test**: Can be tested by soft deleting tasks and verifying recovery mechanism works.

**Acceptance Scenarios**:

1. **Given** user soft-deletes task, **When** task is deleted, **Then** task marked as deleted but not removed from DB
2. **Given** user has soft-deleted tasks, **When** user requests GET /tasks, **Then** deleted tasks are excluded by default
3. **Given** user has soft-deleted tasks, **When** user requests GET /tasks?include_deleted=true, **Then** deleted tasks are included
4. **Given** user wants to recover task, **When** user sends restore request, **Then** task is unmarked as deleted
5. **Given** task is soft-deleted, **When** 30 days pass, **Then** system permanently deletes task (cleanup job)

---

### Edge Cases

- What happens when user creates 1000+ tasks (pagination performance)?
- How does system handle concurrent updates to same task?
- What if NeonDB connection is lost during operation?
- How are timestamps handled across timezones?
- What happens with very long task titles (1000+ characters)?
- How does system handle malformed date formats?
- What if BetterAuth token expires during request?
- How are SQL injection attempts prevented?

## Requirements *(mandatory)*

### Functional Requirements

**Task Management**
- **FR-001**: System MUST allow authenticated users to create tasks with title, description, due_date, priority, and tags
- **FR-002**: System MUST assign unique UUID to each task
- **FR-003**: System MUST automatically set created_at and updated_at timestamps
- **FR-004**: System MUST associate each task with the authenticated user (user_id)
- **FR-005**: System MUST validate task title is not empty and max 500 characters
- **FR-006**: System MUST validate description max 5000 characters
- **FR-007**: System MUST allow users to retrieve all their tasks with pagination
- **FR-008**: System MUST allow users to retrieve single task by ID
- **FR-009**: System MUST allow users to update their own tasks
- **FR-010**: System MUST allow users to delete their own tasks
- **FR-011**: System MUST prevent users from accessing tasks they don't own

**Filtering & Search**
- **FR-012**: System MUST support filtering by completion status (completed/incomplete)
- **FR-013**: System MUST support filtering by priority (low/medium/high)
- **FR-014**: System MUST support filtering by date range (created, due date)
- **FR-015**: System MUST support searching tasks by title/description (case-insensitive)
- **FR-016**: System MUST support sorting by created_at, updated_at, due_date, priority

**Pagination**
- **FR-017**: System MUST implement cursor-based pagination for task lists
- **FR-018**: System MUST default to 20 items per page, max 100 per page
- **FR-019**: System MUST return total count in pagination metadata

**Authentication & Authorization**
- **FR-020**: System MUST validate BetterAuth JWT tokens on all endpoints
- **FR-021**: System MUST extract user_id from validated token
- **FR-022**: System MUST return 401 for invalid/expired tokens
- **FR-023**: System MUST return 403 when user attempts to access another user's tasks

**Data Integrity**
- **FR-024**: System MUST use database transactions for multi-step operations
- **FR-025**: System MUST handle concurrent updates with optimistic locking
- **FR-026**: System MUST validate all inputs before database operations
- **FR-027**: System MUST sanitize inputs to prevent SQL injection

**Error Handling**
- **FR-028**: System MUST return appropriate HTTP status codes (200, 201, 204, 400, 401, 403, 404, 422, 500)
- **FR-029**: System MUST return structured error responses with message and error code
- **FR-030**: System MUST log all errors with request context for debugging

### Key Entities

**Task Model (SQLModel)**
```python
class Task(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    title: str = Field(max_length=500)
    description: str | None = Field(default=None, max_length=5000)
    completed: bool = Field(default=False)
    priority: str = Field(default="medium")  # low, medium, high
    due_date: datetime | None = Field(default=None)
    tags: list[str] = Field(default_factory=list, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: datetime | None = Field(default=None)
    deleted_at: datetime | None = Field(default=None)  # Soft delete
```

**Task API Schemas**
- **TaskCreate**: Input schema for POST /tasks (title, description, due_date, priority, tags)
- **TaskUpdate**: Input schema for PATCH /tasks/{id} (partial updates)
- **TaskResponse**: Output schema with all fields including timestamps
- **TaskList**: Paginated response with tasks array and pagination metadata
- **ErrorResponse**: Standardized error structure

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: API responds to task creation in <200ms (95th percentile)
- **SC-002**: API can handle 100 concurrent requests without errors
- **SC-003**: All endpoints have >95% test coverage
- **SC-004**: Zero SQL injection vulnerabilities (verified by security scan)
- **SC-005**: API follows OpenAPI 3.0 specification with complete documentation
- **SC-006**: All validation errors return helpful messages (not generic errors)
- **SC-007**: Database queries use proper indexing (explain analyze shows no seq scans)
- **SC-008**: 100% of requests are authenticated and authorized correctly
- **SC-009**: Pagination handles edge cases (empty results, last page, invalid cursors)
- **SC-010**: API is compatible with Next.js App Router server actions

## Technical Constraints

### Backend (FastAPI)
- Python 3.11+
- FastAPI 0.104+
- SQLModel for ORM
- Pydantic v2 for validation
- Alembic for migrations
- pytest for testing
- CORS configured for Next.js frontend

### Database (NeonDB)
- PostgreSQL 15+ compatible
- Connection pooling via asyncpg
- SSL/TLS required
- Database migrations via Alembic
- Indexes on user_id, created_at, due_date
- Foreign key constraints enforced

### Authentication (BetterAuth)
- JWT token validation
- Token expiry handling
- User ID extraction from token
- Integration with Next.js auth context

### API Design
- RESTful conventions
- JSON request/response bodies
- OpenAPI/Swagger documentation
- Versioned API (v1)
- CORS headers for Next.js origin
- Rate limiting (future consideration)

### Infrastructure
- Environment variables for config (DATABASE_URL, AUTH_SECRET, etc.)
- Docker container compatible
- Health check endpoint
- Logging to stdout (JSON format)
- Graceful shutdown handling

## Out of Scope

❌ Task collaboration/sharing (multi-user tasks)  
❌ Real-time updates (WebSockets)  
❌ File attachments  
❌ Task comments/notes  
❌ Subtasks or task hierarchies  
❌ Task templates  
❌ Email notifications  
❌ Calendar integration  
❌ Task analytics/reporting  
❌ Bulk operations (bulk delete, bulk update)  
❌ Task archiving (separate from soft delete)  
❌ Task duplication  
❌ Recurring tasks  

## API Endpoints Overview

```
POST   /api/v1/tasks              Create new task
GET    /api/v1/tasks              List tasks (with filters, pagination)
GET    /api/v1/tasks/{id}         Get single task
PATCH  /api/v1/tasks/{id}         Update task
DELETE /api/v1/tasks/{id}         Delete task
POST   /api/v1/tasks/{id}/restore Restore soft-deleted task (P3)
GET    /api/v1/health             Health check
```

## Dependencies

- FastAPI, SQLModel, asyncpg
- BetterAuth integration library
- Alembic for migrations
- pytest, pytest-asyncio for testing
- httpx for test client
- python-dotenv for env management

---

**Next Steps**: Create implementation plan (plan.md) with detailed architecture, database schema, and API contract definitions.
