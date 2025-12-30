# Task Breakdown: Task CRUD API

**Feature**: Task CRUD API Backend  
**Spec**: specs/features/task-crud.md  
**Plan**: specs/features/plan.md  
**Created**: 2025-01-27  
**Status**: Ready for Implementation

## Overview

This document breaks down the implementation into small, testable tasks following Test-Driven Development (TDD). Each task follows the Red-Green-Refactor cycle:

1. **RED**: Write failing tests first
2. **GREEN**: Implement minimal code to pass tests
3. **REFACTOR**: Clean up code while keeping tests green

## Phase 1: Foundation (P1 - Core CRUD)

### Task 1.1: Project Setup and Configuration
**Priority**: P1  
**Estimated Time**: 1 hour  
**Dependencies**: None

**Objective**: Set up FastAPI project structure and basic configuration

**Test Cases**:
- [ ] Test that app starts without errors
- [ ] Test that health endpoint returns 200
- [ ] Test that environment variables are loaded correctly
- [ ] Test that invalid config fails fast on startup

**Implementation Steps**:
1. Create project directory structure
2. Create `requirements.txt` with dependencies
3. Create `.env.example` with required variables
4. Implement `app/config.py` with Pydantic BaseSettings
5. Implement `app/main.py` with FastAPI app initialization
6. Implement basic health check endpoint
7. Add CORS middleware configuration

**Acceptance Criteria**:
- ✅ FastAPI app starts successfully
- ✅ Health endpoint accessible at `/api/v1/health`
- ✅ Environment variables validated on startup
- ✅ CORS configured for Next.js origin

**Files to Create**:
- `backend/app/__init__.py`
- `backend/app/main.py`
- `backend/app/config.py`
- `backend/requirements.txt`
- `backend/.env.example`
- `backend/tests/conftest.py`
- `backend/tests/test_health.py`

---

### Task 1.2: Database Connection Setup
**Priority**: P1  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 1.1

**Objective**: Configure async database connection to NeonDB using SQLModel

**Test Cases**:
- [ ] Test database connection succeeds with valid credentials
- [ ] Test database connection fails gracefully with invalid credentials
- [ ] Test connection pool is created correctly
- [ ] Test session dependency provides valid session

**Implementation Steps**:
1. Create `app/database.py` with async engine setup
2. Configure connection pool settings
3. Create async session factory
4. Implement `get_session()` dependency
5. Add database connection test in health endpoint
6. Handle connection errors gracefully

**Acceptance Criteria**:
- ✅ Database connection established to NeonDB
- ✅ Connection pool configured (size=20)
- ✅ Session dependency works in endpoints
- ✅ Health endpoint shows database status

**Files to Create**:
- `backend/app/database.py`
- `backend/tests/test_database.py`

---

### Task 1.3: Task Model Definition
**Priority**: P1  
**Estimated Time**: 1 hour  
**Dependencies**: Task 1.2

**Objective**: Define Task SQLModel with all fields and validation

**Test Cases**:
- [ ] Test Task model validates title is not empty
- [ ] Test Task model validates title max length (500)
- [ ] Test Task model validates description max length (5000)
- [ ] Test Task model validates priority enum (low/medium/high)
- [ ] Test Task model generates UUID for id
- [ ] Test Task model sets timestamps automatically
- [ ] Test TaskCreate schema accepts valid input
- [ ] Test TaskUpdate schema allows partial updates
- [ ] Test TaskResponse schema serializes correctly

**Implementation Steps**:
1. Create `app/models/task.py` with TaskBase
2. Implement Task table model with all fields
3. Create TaskCreate, TaskUpdate, TaskResponse schemas
4. Add validation rules (title length, priority enum)
5. Add default values (completed=False, priority='medium')
6. Write comprehensive model tests

**Acceptance Criteria**:
- ✅ Task model has all required fields
- ✅ Validation works correctly
- ✅ Schemas defined for create/update/response
- ✅ All model tests pass

**Files to Create**:
- `backend/app/models/__init__.py`
- `backend/app/models/task.py`
- `backend/app/schemas/__init__.py`
- `backend/app/schemas/task.py`
- `backend/tests/test_models.py`

---

### Task 1.4: Database Migration
**Priority**: P1  
**Estimated Time**: 45 minutes  
**Dependencies**: Task 1.3

**Objective**: Create Alembic migration for Task table with indexes

**Test Cases**:
- [ ] Test migration creates task table
- [ ] Test migration creates all indexes
- [ ] Test migration is reversible (downgrade works)
- [ ] Test table has correct constraints

**Implementation Steps**:
1. Initialize Alembic (`alembic init`)
2. Configure `alembic.ini` with NeonDB URL
3. Update `alembic/env.py` for async support
4. Generate initial migration
5. Add indexes (user_id, created_at, due_date)
6. Test migration up and down

**Acceptance Criteria**:
- ✅ Migration creates task table with all fields
- ✅ Indexes created correctly
- ✅ Migration can be applied and reverted
- ✅ Foreign key constraints in place (if needed)

**Files to Create**:
- `backend/alembic.ini`
- `backend/alembic/env.py`
- `backend/alembic/versions/001_create_task_table.py`

---

### Task 1.5: Authentication Middleware
**Priority**: P1  
**Estimated Time**: 2 hours  
**Dependencies**: Task 1.1

**Objective**: Implement JWT token validation with BetterAuth

**Test Cases**:
- [ ] Test valid JWT token extracts user_id correctly
- [ ] Test invalid JWT token returns 401
- [ ] Test expired JWT token returns 401
- [ ] Test missing Authorization header returns 401
- [ ] Test malformed token returns 401
- [ ] Test get_current_user dependency works

**Implementation Steps**:
1. Create `app/core/security.py` with JWT decode function
2. Implement `verify_token()` function
3. Create `get_current_user()` dependency
4. Add error handling for token validation
5. Configure JWT secret from environment
6. Write comprehensive auth tests with mock tokens

**Acceptance Criteria**:
- ✅ JWT tokens validated correctly
- ✅ User ID extracted from valid tokens
- ✅ 401 returned for invalid/missing tokens
- ✅ Dependency can be used in endpoints

**Files to Create**:
- `backend/app/core/__init__.py`
- `backend/app/core/security.py`
- `backend/app/api/deps.py`
- `backend/tests/test_auth.py`

---

### Task 1.6: Task Repository Layer
**Priority**: P1  
**Estimated Time**: 2 hours  
**Dependencies**: Task 1.3, Task 1.4

**Objective**: Implement repository pattern for task database operations

**Test Cases**:
- [ ] Test create_task() inserts task and returns with ID
- [ ] Test get_task_by_id() returns task when exists
- [ ] Test get_task_by_id() returns None when not exists
- [ ] Test get_tasks_by_user() returns only user's tasks
- [ ] Test get_tasks_by_user() returns empty list when no tasks
- [ ] Test repository uses async/await correctly

**Implementation Steps**:
1. Create `app/repositories/task_repository.py`
2. Implement `create_task(session, user_id, task_data)`
3. Implement `get_task_by_id(session, task_id)`
4. Implement `get_tasks_by_user(session, user_id)` (no filters yet)
5. Write repository tests with test database
6. Ensure all queries are parameterized (SQL injection safe)

**Acceptance Criteria**:
- ✅ Can create tasks in database
- ✅ Can retrieve tasks by ID
- ✅ Can retrieve all tasks for a user
- ✅ All operations are async
- ✅ Tests use isolated test database

**Files to Create**:
- `backend/app/repositories/__init__.py`
- `backend/app/repositories/task_repository.py`
- `backend/tests/test_repository.py`

---

### Task 1.7: POST /tasks Endpoint
**Priority**: P1  
**Estimated Time**: 2 hours  
**Dependencies**: Task 1.5, Task 1.6

**Objective**: Implement task creation endpoint with authentication

**Test Cases**:
- [ ] Test authenticated user can create task with valid data
- [ ] Test created task has correct user_id
- [ ] Test created task returns 201 with full task object
- [ ] Test unauthenticated request returns 401
- [ ] Test invalid title (empty) returns 422
- [ ] Test invalid title (too long) returns 422
- [ ] Test invalid priority returns 422
- [ ] Test minimal request (only title) works
- [ ] Test full request (all fields) works

**Implementation Steps**:
1. Create `app/api/v1/endpoints/tasks.py`
2. Implement POST /tasks route
3. Add authentication dependency
4. Validate input with TaskCreate schema
5. Call repository to create task
6. Return TaskResponse with 201 status
7. Add error handling
8. Write integration tests

**Acceptance Criteria**:
- ✅ Endpoint accessible at POST /api/v1/tasks
- ✅ Requires valid JWT token
- ✅ Validates input correctly
- ✅ Creates task in database
- ✅ Returns 201 with created task
- ✅ All tests pass

**Files to Create**:
- `backend/app/api/__init__.py`
- `backend/app/api/v1/__init__.py`
- `backend/app/api/v1/router.py`
- `backend/app/api/v1/endpoints/__init__.py`
- `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_tasks_create.py`

---

### Task 1.8: GET /tasks Endpoint (Basic List)
**Priority**: P1  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 1.7

**Objective**: Implement basic task listing (no filters/pagination yet)

**Test Cases**:
- [ ] Test authenticated user gets their tasks
- [ ] Test user only sees their own tasks (not others')
- [ ] Test empty list returns [] with 200
- [ ] Test tasks ordered by created_at DESC
- [ ] Test unauthenticated request returns 401
- [ ] Test response includes all task fields

**Implementation Steps**:
1. Add GET /tasks route to tasks.py
2. Add authentication dependency
3. Call repository to get user's tasks
4. Return list of TaskResponse
5. Order by created_at descending
6. Write integration tests with multiple users

**Acceptance Criteria**:
- ✅ Endpoint accessible at GET /api/v1/tasks
- ✅ Returns only authenticated user's tasks
- ✅ Tasks ordered by created_at DESC
- ✅ Returns 200 with array of tasks
- ✅ Authorization enforced (can't see others' tasks)

**Files to Create/Modify**:
- Modify `backend/app/api/v1/endpoints/tasks.py`
- Modify `backend/app/repositories/task_repository.py`
- `backend/tests/test_tasks_list.py`

---

### Task 1.9: GET /tasks/{id} Endpoint
**Priority**: P1  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 1.8

**Objective**: Implement single task retrieval with authorization

**Test Cases**:
- [ ] Test user can get their own task by ID
- [ ] Test user cannot get another user's task (403)
- [ ] Test non-existent task returns 404
- [ ] Test unauthenticated request returns 401
- [ ] Test invalid UUID format returns 422
- [ ] Test response includes all task fields

**Implementation Steps**:
1. Add GET /tasks/{id} route
2. Add authentication dependency
3. Retrieve task from repository
4. Check task belongs to authenticated user (authorization)
5. Return 404 if not found
6. Return 403 if belongs to different user
7. Write tests for all scenarios

**Acceptance Criteria**:
- ✅ Endpoint accessible at GET /api/v1/tasks/{id}
- ✅ Returns task if owned by user
- ✅ Returns 403 if owned by different user
- ✅ Returns 404 if task doesn't exist
- ✅ Authorization enforced correctly

**Files to Create/Modify**:
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_tasks_get.py`

---

### Task 1.10: Integration Testing & Documentation
**Priority**: P1  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 1.9

**Objective**: Complete Phase 1 testing and documentation

**Test Cases**:
- [ ] Test complete workflow (create → list → get)
- [ ] Test multiple users don't see each other's tasks
- [ ] Test all error scenarios covered
- [ ] Test code coverage >95% for Phase 1

**Implementation Steps**:
1. Write end-to-end integration tests
2. Check test coverage report
3. Add missing tests to reach 95%
4. Update OpenAPI documentation
5. Create README for backend
6. Document environment setup
7. Create example .env file

**Acceptance Criteria**:
- ✅ All Phase 1 tests pass
- ✅ Test coverage >95%
- ✅ OpenAPI docs complete
- ✅ README with setup instructions
- ✅ Can run locally with docker-compose (optional)

**Files to Create**:
- `backend/tests/test_integration.py`
- `backend/README.md`
- `backend/.env.example`
- `backend/docker-compose.yml` (optional)

---

## Phase 2: Full CRUD (P2 - Update & Delete)

### Task 2.1: PATCH /tasks/{id} Endpoint
**Priority**: P2  
**Estimated Time**: 2 hours  
**Dependencies**: Task 1.10

**Objective**: Implement task update with partial updates support

**Test Cases**:
- [ ] Test user can update their own task
- [ ] Test partial update (only title)
- [ ] Test partial update (multiple fields)
- [ ] Test completed=true sets completed_at
- [ ] Test completed=false clears completed_at
- [ ] Test user cannot update another user's task (403)
- [ ] Test invalid field values return 422
- [ ] Test updated_at timestamp is updated
- [ ] Test unknown fields are ignored

**Implementation Steps**:
1. Add update_task() to repository
2. Implement PATCH /tasks/{id} route
3. Handle partial updates (only provided fields)
4. Set completed_at when completed changes to true
5. Clear completed_at when completed changes to false
6. Update updated_at timestamp
7. Add authorization check
8. Write comprehensive tests

**Acceptance Criteria**:
- ✅ Can update any task field
- ✅ Partial updates work correctly
- ✅ completed_at logic works
- ✅ updated_at updated automatically
- ✅ Authorization enforced

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_tasks_update.py`

---

### Task 2.2: DELETE /tasks/{id} Endpoint
**Priority**: P2  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 2.1

**Objective**: Implement task deletion (hard delete for now)

**Test Cases**:
- [ ] Test user can delete their own task
- [ ] Test deleted task returns 204
- [ ] Test deleted task not in GET /tasks
- [ ] Test GET deleted task returns 404
- [ ] Test user cannot delete another user's task (403)
- [ ] Test deleting non-existent task returns 404
- [ ] Test unauthenticated request returns 401

**Implementation Steps**:
1. Add delete_task() to repository
2. Implement DELETE /tasks/{id} route
3. Add authorization check
4. Return 204 on success
5. Handle not found and forbidden cases
6. Write deletion tests

**Acceptance Criteria**:
- ✅ Can delete own tasks
- ✅ Returns 204 on success
- ✅ Deleted task not retrievable
- ✅ Authorization enforced

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_tasks_delete.py`

---

### Task 2.3: Error Handling & Custom Exceptions
**Priority**: P2  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 2.2

**Objective**: Implement consistent error handling across all endpoints

**Test Cases**:
- [ ] Test NotFoundError returns 404 with message
- [ ] Test ForbiddenError returns 403 with message
- [ ] Test ValidationError returns 422 with details
- [ ] Test DatabaseError returns 500 with generic message
- [ ] Test all errors have consistent format
- [ ] Test error messages are helpful

**Implementation Steps**:
1. Create `app/core/exceptions.py` with custom exceptions
2. Create exception handlers in main.py
3. Update all endpoints to use custom exceptions
4. Ensure error responses have consistent structure
5. Don't leak sensitive info in error messages
6. Write error handling tests

**Acceptance Criteria**:
- ✅ All errors have consistent format
- ✅ Error messages are user-friendly
- ✅ No sensitive data in error responses
- ✅ Status codes correct for each error type

**Files to Create/Modify**:
- `backend/app/core/exceptions.py`
- `backend/app/schemas/error.py`
- Modify `backend/app/main.py`
- Update all endpoint files
- `backend/tests/test_errors.py`

---

## Phase 3: Advanced Features (P2 - Filtering & Pagination)

### Task 3.1: Cursor-Based Pagination
**Priority**: P2  
**Estimated Time**: 3 hours  
**Dependencies**: Task 2.3

**Objective**: Implement cursor-based pagination for scalable task listing

**Test Cases**:
- [ ] Test first page returns correct items
- [ ] Test subsequent pages use cursor correctly
- [ ] Test last page has has_more=false
- [ ] Test empty results handled correctly
- [ ] Test invalid cursor returns 400
- [ ] Test limit parameter works (default 20, max 100)
- [ ] Test pagination metadata correct (next_cursor, total_count)

**Implementation Steps**:
1. Create `app/core/pagination.py` with cursor logic
2. Implement cursor encoding/decoding (base64)
3. Update repository to support cursor pagination
4. Add pagination query params to GET /tasks
5. Return pagination metadata in response
6. Write pagination tests with various scenarios

**Acceptance Criteria**:
- ✅ Cursor pagination works correctly
- ✅ Handles edge cases (empty, last page)
- ✅ Limit parameter validated
- ✅ Pagination metadata accurate

**Files to Create/Modify**:
- `backend/app/core/pagination.py`
- `backend/app/schemas/pagination.py`
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_pagination.py`

---

### Task 3.2: Filtering (Completed, Priority)
**Priority**: P2  
**Estimated Time**: 2 hours  
**Dependencies**: Task 3.1

**Objective**: Add filtering by completion status and priority

**Test Cases**:
- [ ] Test filter by completed=true returns only completed
- [ ] Test filter by completed=false returns only incomplete
- [ ] Test filter by priority=high returns only high priority
- [ ] Test filter by priority=low,medium returns multiple priorities
- [ ] Test multiple filters combined work correctly
- [ ] Test filters work with pagination

**Implementation Steps**:
1. Add filter parameters to GET /tasks
2. Update repository to build filtered queries
3. Support multiple filter values (e.g., priority in [low, high])
4. Combine filters with AND logic
5. Ensure filters work with pagination
6. Write filter tests

**Acceptance Criteria**:
- ✅ Can filter by completed status
- ✅ Can filter by priority
- ✅ Multiple filters work together
- ✅ Filters don't break pagination

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_filters.py`

---

### Task 3.3: Search Functionality
**Priority**: P2  
**Estimated Time**: 2 hours  
**Dependencies**: Task 3.2

**Objective**: Implement case-insensitive search in title and description

**Test Cases**:
- [ ] Test search finds tasks by title
- [ ] Test search finds tasks by description
- [ ] Test search is case-insensitive
- [ ] Test search with special characters works
- [ ] Test search returns empty if no matches
- [ ] Test search works with other filters
- [ ] Test search performance with large dataset

**Implementation Steps**:
1. Add search parameter to GET /tasks
2. Implement ILIKE query in repository (PostgreSQL)
3. Search in both title and description fields
4. Sanitize search input
5. Combine search with filters and pagination
6. Write search tests

**Acceptance Criteria**:
- ✅ Search works in title and description
- ✅ Case-insensitive matching
- ✅ Special characters handled safely
- ✅ Combines with filters and pagination

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_search.py`

---

### Task 3.4: Sorting Options
**Priority**: P2  
**Estimated Time**: 1.5 hours  
**Dependencies**: Task 3.3

**Objective**: Add sorting by created_at, due_date, priority

**Test Cases**:
- [ ] Test sort by created_at ASC
- [ ] Test sort by created_at DESC (default)
- [ ] Test sort by due_date ASC
- [ ] Test sort by priority (high→low)
- [ ] Test sorting with null due_dates
- [ ] Test sorting works with filters and pagination

**Implementation Steps**:
1. Add sort and order parameters to GET /tasks
2. Validate sort field (created_at, due_date, priority)
3. Validate order (asc, desc)
4. Update repository to apply sorting
5. Handle null values correctly
6. Write sorting tests

**Acceptance Criteria**:
- ✅ Can sort by multiple fields
- ✅ ASC and DESC work correctly
- ✅ Null values handled properly
- ✅ Sorting works with pagination

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_sorting.py`

---

### Task 3.5: Database Optimization
**Priority**: P2  
**Estimated Time**: 2 hours  
**Dependencies**: Task 3.4

**Objective**: Optimize queries and add missing indexes

**Test Cases**:
- [ ] Test EXPLAIN ANALYZE shows no sequential scans
- [ ] Test queries use indexes correctly
- [ ] Test query performance <200ms with 10k records
- [ ] Test connection pooling works under load
- [ ] Test concurrent requests don't deadlock

**Implementation Steps**:
1. Run EXPLAIN ANALYZE on all queries
2. Add missing indexes (completed, priority)
3. Create composite indexes if needed
4. Test query performance with large dataset
5. Optimize N+1 query issues (if any)
6. Add database query logging (dev only)

**Acceptance Criteria**:
- ✅ All queries use indexes
- ✅ No sequential scans on large tables
- ✅ Query performance meets SLA (<200ms)
- ✅ Connection pooling optimized

**Files to Create/Modify**:
- Create new Alembic migration for indexes
- Modify query logging in config
- `backend/tests/test_performance.py`

---

## Phase 4: Polish (P3 - Optional)

### Task 4.1: Soft Delete Implementation
**Priority**: P3  
**Estimated Time**: 2 hours  
**Dependencies**: Task 3.5

**Objective**: Change DELETE to soft delete (set deleted_at)

**Test Cases**:
- [ ] Test DELETE sets deleted_at instead of removing
- [ ] Test soft-deleted tasks excluded from GET /tasks by default
- [ ] Test include_deleted=true shows deleted tasks
- [ ] Test soft-deleted tasks still accessible by ID with flag
- [ ] Test GET /tasks/{id} returns 404 for soft-deleted by default

**Implementation Steps**:
1. Update delete_task() to set deleted_at timestamp
2. Update get_tasks_by_user() to filter deleted_at IS NULL
3. Add include_deleted query parameter
4. Update tests for soft delete behavior
5. Create migration if schema changes needed

**Acceptance Criteria**:
- ✅ Tasks soft-deleted by default
- ✅ Deleted tasks hidden from listings
- ✅ Can include deleted tasks with flag
- ✅ All tests updated and passing

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- Update tests
- Create migration if needed

---

### Task 4.2: Restore Deleted Task
**Priority**: P3  
**Estimated Time**: 1 hour  
**Dependencies**: Task 4.1

**Objective**: Add endpoint to restore soft-deleted tasks

**Test Cases**:
- [ ] Test POST /tasks/{id}/restore undeletes task
- [ ] Test restored task appears in GET /tasks
- [ ] Test cannot restore task that's not deleted
- [ ] Test authorization enforced (only owner can restore)

**Implementation Steps**:
1. Add restore_task() to repository
2. Implement POST /tasks/{id}/restore endpoint
3. Set deleted_at to NULL
4. Add authorization check
5. Write restore tests

**Acceptance Criteria**:
- ✅ Can restore soft-deleted tasks
- ✅ Restored tasks appear in listings
- ✅ Authorization enforced

**Files to Create/Modify**:
- Modify `backend/app/repositories/task_repository.py`
- Modify `backend/app/api/v1/endpoints/tasks.py`
- `backend/tests/test_restore.py`

---

### Task 4.3: Cleanup Job for Old Deleted Tasks
**Priority**: P3  
**Estimated Time**: 2 hours  
**Dependencies**: Task 4.2

**Objective**: Create background job to permanently delete old soft-deleted tasks

**Test Cases**:
- [ ] Test cleanup deletes tasks deleted >30 days ago
- [ ] Test cleanup doesn't delete recent soft-deleted tasks
- [ ] Test cleanup doesn't delete non-deleted tasks
- [ ] Test cleanup can be run manually
- [ ] Test cleanup logs statistics

**Implementation Steps**:
1. Create `app/jobs/cleanup.py`
2. Implement cleanup function (delete where deleted_at < now() - 30 days)
3. Add CLI command to run cleanup
4. Add scheduling option (cron/celery)
5. Log cleanup statistics
6. Write cleanup tests

**Acceptance Criteria**:
- ✅ Cleanup deletes old soft-deleted tasks
- ✅ Can be run manually or scheduled
- ✅ Logs useful statistics
- ✅ Tests verify correct behavior

**Files to Create**:
- `backend/app/jobs/__init__.py`
- `backend/app/jobs/cleanup.py`
- `backend/tests/test_cleanup.py`

---

### Task 4.4: Comprehensive Logging
**Priority**: P3  
**Estimated Time**: 2 hours  
**Dependencies**: Task 4.3

**Objective**: Add structured JSON logging for all operations

**Test Cases**:
- [ ] Test all API requests are logged
- [ ] Test errors include full context
- [ ] Test logs are structured JSON
- [ ] Test sensitive data not logged (tokens, passwords)
- [ ] Test request tracing with correlation ID

**Implementation Steps**:
1. Configure logging in main.py (JSON format)
2. Add request ID middleware
3. Log all API requests with duration
4. Log all errors with context
5. Add correlation ID to responses
6. Ensure no sensitive data logged

**Acceptance Criteria**:
- ✅ All requests logged with timing
- ✅ All errors logged with context
- ✅ Logs in structured JSON format
- ✅ No sensitive data in logs
- ✅ Request tracing works

**Files to Create/Modify**:
- `backend/app/core/logging.py`
- Modify `backend/app/main.py`
- Add middleware for request logging

---

### Task 4.5: Security Audit & Final Testing
**Priority**: P3  
**Estimated Time**: 3 hours  
**Dependencies**: Task 4.4

**Objective**: Security review and final testing before production

**Test Cases**:
- [ ] Test SQL injection attempts blocked
- [ ] Test XSS attempts sanitized
- [ ] Test CSRF protection (if needed)
- [ ] Test rate limiting (if implemented)
- [ ] Test authentication bypass attempts fail
- [ ] Test authorization bypass attempts fail
- [ ] Load testing (100 concurrent requests)

**Implementation Steps**:
1. Run security scanner (e.g., bandit)
2. Test for SQL injection vulnerabilities
3. Test for XSS vulnerabilities
4. Review authentication/authorization logic
5. Run load tests
6. Fix any issues found
7. Document security considerations

**Acceptance Criteria**:
- ✅ No SQL injection vulnerabilities
- ✅ No XSS vulnerabilities
- ✅ Auth/authz properly enforced
- ✅ Load tests pass (100 concurrent users)
- ✅ Security checklist completed

**Files to Create**:
- `backend/SECURITY.md`
- `backend/tests/test_security.py`
- Load test scripts

---

## Summary

### Phase 1 (P1): 10 tasks, ~15 hours
Foundation with basic CRUD and authentication

### Phase 2 (P2): 3 tasks, ~5 hours
Complete CRUD with update and delete

### Phase 3 (P2): 5 tasks, ~10.5 hours
Advanced querying with filters, search, sorting, optimization

### Phase 4 (P3): 5 tasks, ~10 hours
Polish with soft delete, logging, security

### Total: 23 tasks, ~40.5 hours

## Testing Strategy

**Every task follows TDD**:
1. Write tests first (RED)
2. Implement minimal code (GREEN)
3. Refactor while keeping tests green (REFACTOR)

**Test Coverage Requirements**:
- Overall: >95%
- Critical paths (auth, authorization): 100%
- All edge cases covered

**Test Types**:
- Unit tests (models, utils, business logic)
- Integration tests (API endpoints with DB)
- Security tests (injection, auth bypass)
- Performance tests (query optimization)

## Next Steps

1. ✅ Spec created
2. ✅ Plan created
3. ✅ Tasks created
4. ⏭️ **Start Task 1.1**: Project Setup and Configuration

---

**Ready to implement?** Start with Task 1.1 and follow the TDD cycle!

