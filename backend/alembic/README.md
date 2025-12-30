# Database Migrations

This directory contains Alembic database migrations for the Task CRUD API.

## Commands

### Create a new migration

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "description of changes"

# Create empty migration
alembic revision -m "description of changes"
```

### Apply migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Apply next migration
alembic upgrade +1

# Apply to specific revision
alembic upgrade <revision_id>
```

### Rollback migrations

```bash
# Rollback one migration
alembic downgrade -1

# Rollback to specific revision
alembic downgrade <revision_id>

# Rollback all migrations
alembic downgrade base
```

### View migration history

```bash
# Show current revision
alembic current

# Show migration history
alembic history

# Show pending migrations
alembic history --indicate-current
```

## Migration Files

Migrations are stored in `versions/` directory with timestamp-based naming:

```
YYYYMMDD_HHMM_<revision>_<description>.py
```

### Current Migrations

- `20250127_0001_create_task_table.py` - Initial task table with indexes

## Indexes

The task table has the following indexes for performance:

1. **idx_task_user_id** - Speed up filtering by user
2. **idx_task_created_at** - Speed up sorting and pagination
3. **idx_task_completed** - Speed up filtering by completion status
4. **idx_task_due_date** - Partial index for tasks with due dates
5. **idx_task_deleted_at** - Partial index for soft delete queries

## Notes

- Migrations run asynchronously using SQLAlchemy async engine
- Database URL is pulled from `app.config.settings.DATABASE_URL`
- All models must be imported in `env.py` for autogenerate to work
- Always test migrations on a dev database before production
