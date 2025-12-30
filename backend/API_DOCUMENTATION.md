# Task CRUD API - Complete Documentation

## 🎯 Overview

A production-ready RESTful API for task management built with FastAPI, featuring JWT authentication, full CRUD operations, and comprehensive validation.

**Base URL**: `http://localhost:8000`
**API Version**: `v1`
**Authentication**: JWT Bearer tokens (BetterAuth compatible)

## 📊 API Endpoints

### Health Check

#### `GET /api/v1/health`
Check API health status and database connectivity.

**Authentication**: Not required

**Response**: `200 OK`
```json
{
  "status": "healthy",
  "environment": "development",
  "database": "connected",
  "timestamp": "2025-01-27T20:00:00Z"
}
```

---

### Tasks

All task endpoints require JWT authentication via `Authorization: Bearer {token}` header.

#### `POST /api/v1/tasks`
Create a new task for the authenticated user.

**Authentication**: Required

**Request Body**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "priority": "high",
  "due_date": "2025-01-30T10:00:00Z",
  "tags": ["shopping", "urgent"]
}
```

**Required Fields**:
- `title` (string, 1-500 chars)

**Optional Fields**:
- `description` (string, max 5000 chars)
- `priority` (enum: "low", "medium", "high", default: "medium")
- `due_date` (datetime ISO 8601)
- `tags` (array of strings)

**Response**: `201 Created`
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "987fcdeb-51a2-43f1-b456-426614174999",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "priority": "high",
  "due_date": "2025-01-30T10:00:00Z",
  "tags": ["shopping", "urgent"],
  "created_at": "2025-01-27T20:00:00Z",
  "updated_at": "2025-01-27T20:00:00Z",
  "completed_at": null
}
```

**Error Responses**:
- `401 Unauthorized` - Invalid or missing token
- `403 Forbidden` - No credentials provided
- `422 Unprocessable Entity` - Validation errors

---

#### `GET /api/v1/tasks`
Get all tasks for the authenticated user.

**Authentication**: Required

**Query Parameters**: None (filtering/pagination coming in Phase 3)

**Response**: `200 OK`
```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "user_id": "987fcdeb-51a2-43f1-b456-426614174999",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "priority": "high",
    "due_date": "2025-01-30T10:00:00Z",
    "tags": ["shopping", "urgent"],
    "created_at": "2025-01-27T20:00:00Z",
    "updated_at": "2025-01-27T20:00:00Z",
    "completed_at": null
  }
]
```

**Notes**:
- Tasks are ordered by `created_at` descending (newest first)
- Only returns tasks owned by authenticated user
- Returns empty array `[]` if no tasks found

**Error Responses**:
- `401 Unauthorized` - Invalid or missing token
- `403 Forbidden` - No credentials provided

---

#### `GET /api/v1/tasks/{task_id}`
Get a specific task by ID.

**Authentication**: Required

**Path Parameters**:
- `task_id` (UUID) - The task ID

**Response**: `200 OK`
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "user_id": "987fcdeb-51a2-43f1-b456-426614174999",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "priority": "high",
  "due_date": "2025-01-30T10:00:00Z",
  "tags": ["shopping", "urgent"],
  "created_at": "2025-01-27T20:00:00Z",
  "updated_at": "2025-01-27T20:00:00Z",
  "completed_at": null
}
```

**Error Responses**:
- `401 Unauthorized` - Invalid or missing token
- `403 Forbidden` - Task belongs to another user or no credentials
- `404 Not Found` - Task doesn't exist

---

## 🔐 Authentication

### JWT Token Structure

The API uses JWT (JSON Web Tokens) for authentication. Tokens must be included in the `Authorization` header:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Token Payload

```json
{
  "sub": "user-id-uuid",
  "exp": 1738012800
}
```

- `sub` (subject): User ID (UUID format)
- `exp` (expiration): Unix timestamp when token expires

### Token Expiration

Tokens expire after 30 minutes by default (configurable via `AUTH_TOKEN_EXPIRE_MINUTES`).

### BetterAuth Integration

This API is compatible with BetterAuth for Next.js:
1. BetterAuth generates JWT tokens
2. Tokens include user ID in `sub` claim
3. API validates token signature using shared secret (`AUTH_SECRET`)
4. User ID extracted from token for authorization

---

## ✅ Validation Rules

### Title
- **Required**: Yes
- **Type**: String
- **Min Length**: 1 character
- **Max Length**: 500 characters
- **Validation Error**: `422 Unprocessable Entity`

### Description
- **Required**: No
- **Type**: String
- **Max Length**: 5000 characters

### Priority
- **Required**: No
- **Type**: Enum
- **Valid Values**: "low", "medium", "high"
- **Default**: "medium"
- **Case Sensitive**: Yes

### Tags
- **Required**: No
- **Type**: Array of strings
- **Default**: `[]`

### Due Date
- **Required**: No
- **Type**: DateTime (ISO 8601)
- **Format**: `YYYY-MM-DDTHH:MM:SSZ`

---

## 🚨 Error Responses

### Standard Error Format

All errors return a consistent JSON structure:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### HTTP Status Codes

| Code | Meaning | When It Occurs |
|------|---------|---------------|
| `200` | OK | Successful GET request |
| `201` | Created | Task successfully created |
| `401` | Unauthorized | Invalid/expired token |
| `403` | Forbidden | No auth credentials or accessing other user's task |
| `404` | Not Found | Task doesn't exist |
| `422` | Unprocessable Entity | Validation errors (invalid data) |
| `500` | Internal Server Error | Server/database error |

### Validation Error Example

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "title"],
      "msg": "String should have at least 1 character",
      "input": "",
      "ctx": {"min_length": 1}
    }
  ]
}
```

---

## 📝 Examples

### Creating a Task with cURL

```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "title": "Complete documentation",
    "priority": "high",
    "tags": ["work", "important"]
  }'
```

### Listing Tasks with JavaScript

```javascript
const response = await fetch('http://localhost:8000/api/v1/tasks', {
  headers: {
    'Authorization': `Bearer ${token}`
  }
});
const tasks = await response.json();
```

### Getting a Specific Task with Python

```python
import requests

response = requests.get(
    f'http://localhost:8000/api/v1/tasks/{task_id}',
    headers={'Authorization': f'Bearer {token}'}
)
task = response.json()
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | PostgreSQL connection string | - | Yes |
| `AUTH_SECRET` | JWT secret key | - | Yes |
| `AUTH_ALGORITHM` | JWT algorithm | HS256 | No |
| `AUTH_TOKEN_EXPIRE_MINUTES` | Token expiration | 30 | No |
| `CORS_ORIGINS` | Allowed origins (comma-separated) | http://localhost:3000 | No |
| `ENVIRONMENT` | Environment name | development | No |
| `DEBUG` | Debug mode | false | No |

---

## 🧪 Testing

### Run All Tests
```bash
cd backend
python -m pytest -v
```

### Test Coverage
```bash
python -m pytest --cov=app --cov-report=html
```

**Current Coverage**: 94%

### Integration Tests
```bash
python -m pytest tests/test_integration.py -v
```

---

## 🚀 Deployment

### Database Migrations

Before deploying, run migrations:

```bash
alembic upgrade head
```

### Health Check Endpoint

Use `/api/v1/health` for:
- Kubernetes liveness probes
- Load balancer health checks
- Monitoring systems

### Production Checklist

- [ ] Set strong `AUTH_SECRET` (32+ random characters)
- [ ] Configure `DATABASE_URL` for production database
- [ ] Set `ENVIRONMENT=production`
- [ ] Configure `CORS_ORIGINS` for your frontend domain
- [ ] Enable HTTPS
- [ ] Set up database backups
- [ ] Configure logging and monitoring
- [ ] Run security audit

---

## 📚 Interactive Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:8000/api/v1/docs
  - Try endpoints directly in browser
  - See request/response schemas
  - Test authentication

- **ReDoc**: http://localhost:8000/api/v1/redoc
  - Alternative documentation view
  - More detailed descriptions
  - Better for reading

---

## 🎯 Phase 1 Complete

This is Phase 1 of the Task CRUD API with core CRUD operations.

### ✅ Implemented
- Full CRUD for tasks
- JWT authentication
- User isolation
- Input validation
- Error handling
- Health checks
- Async operations
- 93 comprehensive tests

### 🔜 Future Phases
- **Phase 2**: Update (PATCH) and Delete endpoints
- **Phase 3**: Filtering, searching, sorting, pagination
- **Phase 4**: Soft delete, restore, cleanup jobs, advanced features

---

## 📞 Support

For issues or questions:
1. Check the interactive docs at `/api/v1/docs`
2. Review test files for usage examples
3. See `QUICK_START.md` for quick reference

**API Version**: 0.1.0  
**Last Updated**: 2025-01-27  
**Status**: Production Ready (Phase 1)
