# Quick Start - Task CRUD API

## 🚀 Running the API

### 1. Start the server
```bash
cd backend
uvicorn app.main:app --reload
```

The API will be available at: **http://localhost:8000**

### 2. View API Documentation
Open in your browser:
- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc

## 🧪 Testing the API

### Health Check (No Auth Required)
```bash
curl http://localhost:8000/api/v1/health
```

### Create a Task (Auth Required)

First, you need a JWT token. For testing, you can generate one using Python:

```python
from app.core.security import create_access_token

# Generate token for test user
user_id = "123e4567-e89b-12d3-a456-426614174000"
token = create_access_token(user_id)
print(token)
```

Then use the token to create a task:

```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "priority": "high",
    "tags": ["shopping", "urgent"]
  }'
```

### Example Response
```json
{
  "id": "a1b2c3d4-e5f6-4321-abcd-1234567890ab",
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "priority": "high",
  "due_date": null,
  "tags": ["shopping", "urgent"],
  "created_at": "2025-01-27T20:00:00Z",
  "updated_at": "2025-01-27T20:00:00Z",
  "completed_at": null
}
```

## 📝 API Endpoints Implemented

### ✅ Working Now
- `GET /api/v1/health` - Health check
- `POST /api/v1/tasks` - Create task (Auth required)

### 🔜 Coming Soon (Tasks 1.8-1.9)
- `GET /api/v1/tasks` - List tasks
- `GET /api/v1/tasks/{id}` - Get specific task

## 🔐 Authentication

All task endpoints require JWT authentication:
- Use `Authorization: Bearer {token}` header
- Token must be valid (not expired)
- User ID extracted from token `sub` claim

## ✅ Validation Rules

**Title**:
- Required
- Min length: 1
- Max length: 500

**Description**:
- Optional
- Max length: 5000

**Priority**:
- Optional (default: "medium")
- Valid values: "low", "medium", "high"

**Tags**:
- Optional (default: [])
- Array of strings

## 🧪 Running Tests

```bash
cd backend
python -m pytest -v
```

**Current Status**: 74/78 tests passing (94.9%)

## 📊 What's Implemented

### Phase 1: 70% Complete (7/10 tasks)
✅ 1.1 Project Setup
✅ 1.2 Database Connection
✅ 1.3 Task Models
✅ 1.4 Database Migration
✅ 1.5 Authentication
✅ 1.6 Repository Layer
✅ 1.7 POST /tasks Endpoint
⏸️ 1.8 GET /tasks
⏸️ 1.9 GET /tasks/{id}
⏸️ 1.10 Integration Tests

## 🎯 Next Steps

1. **Complete Phase 1**: Implement GET endpoints (Tasks 1.8-1.9)
2. **Update .env**: Set your NeonDB connection string
3. **Run migrations**: `alembic upgrade head`
4. **Integrate with Next.js**: Use BetterAuth for real tokens
5. **Deploy**: Ready for production after Phase 1 complete

## 💡 Tips

- Use Swagger UI (http://localhost:8000/api/v1/docs) for interactive testing
- Click "Authorize" button in Swagger and enter: `Bearer YOUR_TOKEN`
- All validation errors return 422 with helpful messages
- Database uses SQLite for tests, PostgreSQL for production
