# Task CRUD API - Backend

FastAPI backend for task management with authentication using BetterAuth.

## Tech Stack

- **FastAPI** - Modern, fast web framework
- **SQLModel** - SQL databases with Python type hints
- **NeonDB** - Serverless PostgreSQL
- **BetterAuth** - JWT authentication
- **Pytest** - Testing framework

## Project Structure

```
backend/
├── app/
│   ├── api/v1/endpoints/    # API route handlers
│   ├── core/                # Core utilities (auth, exceptions)
│   ├── models/              # SQLModel database models
│   ├── repositories/        # Database operations
│   ├── schemas/             # Pydantic schemas
│   ├── services/            # Business logic
│   ├── config.py            # Configuration
│   └── main.py              # FastAPI app
├── tests/                   # Test suite
├── alembic/                 # Database migrations
└── requirements.txt         # Dependencies
```

## Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements-dev.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 3. Run Tests

```bash
pytest
```

### 4. Run Development Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access API Documentation

- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `AUTH_SECRET` | JWT secret key | Required |
| `AUTH_ALGORITHM` | JWT algorithm | HS256 |
| `API_V1_PREFIX` | API version prefix | /api/v1 |
| `CORS_ORIGINS` | Allowed CORS origins | http://localhost:3000 |
| `ENVIRONMENT` | Environment name | development |
| `DEBUG` | Debug mode | false |
| `LOG_LEVEL` | Logging level | INFO |

## API Endpoints

### Health Check
- `GET /api/v1/health` - Service health status

### Tasks (Coming Soon)
- `POST /api/v1/tasks` - Create task
- `GET /api/v1/tasks` - List tasks
- `GET /api/v1/tasks/{id}` - Get task
- `PATCH /api/v1/tasks/{id}` - Update task
- `DELETE /api/v1/tasks/{id}` - Delete task

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_health.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Format code
black app/ tests/

# Lint code
ruff app/ tests/

# Type checking
mypy app/
```

## Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Testing Strategy

This project follows **Test-Driven Development (TDD)**:

1. **RED**: Write failing tests first
2. **GREEN**: Implement minimal code to pass
3. **REFACTOR**: Clean up while keeping tests green

### Test Coverage Goals
- Overall: >95%
- Critical paths (auth, authorization): 100%

## Contributing

1. Follow TDD approach
2. Write tests before implementation
3. Keep test coverage >95%
4. Follow code style (Black, Ruff)
5. Update documentation

## License

[Your License Here]
