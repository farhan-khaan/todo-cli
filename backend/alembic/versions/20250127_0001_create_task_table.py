"""create task table

Revision ID: 0001
Revises: 
Create Date: 2025-01-27 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel
from sqlalchemy.dialects.postgresql import UUID, JSONB


# revision identifiers, used by Alembic.
revision = '0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create task table with indexes"""
    # Create task table
    op.create_table(
        'task',
        sa.Column('id', UUID(), nullable=False),
        sa.Column('user_id', UUID(), nullable=False),
        sa.Column('title', sa.String(length=500), nullable=False),
        sa.Column('description', sa.String(length=5000), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('priority', sa.String(length=20), nullable=False, server_default='medium'),
        sa.Column('due_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('tags', JSONB, nullable=False, server_default='[]'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('completed_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.CheckConstraint("priority IN ('low', 'medium', 'high')", name='task_priority_check')
    )
    
    # Create indexes
    op.create_index('idx_task_user_id', 'task', ['user_id'])
    op.create_index('idx_task_created_at', 'task', [sa.text('created_at DESC')])
    op.create_index('idx_task_completed', 'task', ['completed'])
    
    # Partial indexes (conditional)
    op.create_index(
        'idx_task_due_date',
        'task',
        ['due_date'],
        postgresql_where=sa.text('due_date IS NOT NULL')
    )
    op.create_index(
        'idx_task_deleted_at',
        'task',
        ['deleted_at'],
        postgresql_where=sa.text('deleted_at IS NULL')
    )


def downgrade() -> None:
    """Drop task table and indexes"""
    # Drop indexes first
    op.drop_index('idx_task_deleted_at', 'task')
    op.drop_index('idx_task_due_date', 'task')
    op.drop_index('idx_task_completed', 'task')
    op.drop_index('idx_task_created_at', 'task')
    op.drop_index('idx_task_user_id', 'task')
    
    # Drop table
    op.drop_table('task')
