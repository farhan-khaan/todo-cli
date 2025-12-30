"""Task CRUD endpoints"""

from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException, status, Response

from app.api.deps import CurrentUser, DatabaseSession
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.repositories.task_repository import TaskRepository


router = APIRouter()


@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    current_user: CurrentUser,
    session: DatabaseSession
) -> TaskResponse:
    """
    Create a new task.
    
    Requires authentication.
    """
    # Parse user_id as UUID
    user_id = UUID(current_user)
    
    # Create task via repository
    repo = TaskRepository(session)
    task = await repo.create(user_id=user_id, task_data=task_data)
    
    return TaskResponse.model_validate(task)


@router.get("/tasks", response_model=List[TaskResponse])
async def list_tasks(
    current_user: CurrentUser,
    session: DatabaseSession
) -> List[TaskResponse]:
    """
    Get all tasks for the authenticated user.
    
    Returns tasks ordered by created_at (newest first).
    Requires authentication.
    """
    # Parse user_id as UUID
    user_id = UUID(current_user)
    
    # Get tasks via repository
    repo = TaskRepository(session)
    tasks = await repo.get_by_user(user_id)
    
    return [TaskResponse.model_validate(task) for task in tasks]


@router.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: UUID,
    current_user: CurrentUser,
    session: DatabaseSession
) -> TaskResponse:
    """
    Get a specific task by ID.
    
    Returns 404 if task not found.
    Returns 403 if task belongs to another user.
    Requires authentication.
    """
    # Parse user_id as UUID
    user_id = UUID(current_user)
    
    # Get task via repository
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Check authorization - task must belong to user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this task"
        )
    
    return TaskResponse.model_validate(task)


@router.patch("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    task_data: TaskUpdate,
    current_user: CurrentUser,
    session: DatabaseSession
) -> TaskResponse:
    """
    Update a task (partial update supported).
    
    Only provided fields will be updated.
    Sets completed_at when marking as completed.
    
    Returns 404 if task not found.
    Returns 403 if task belongs to another user.
    Requires authentication.
    """
    # Parse user_id as UUID
    user_id = UUID(current_user)
    
    # Get task via repository
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Check authorization
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )
    
    # Update task
    updated_task = await repo.update(task_id, task_data)
    
    return TaskResponse.model_validate(updated_task)


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: UUID,
    current_user: CurrentUser,
    session: DatabaseSession
) -> Response:
    """
    Delete a task.
    
    Returns 204 No Content on success.
    Returns 404 if task not found.
    Returns 403 if task belongs to another user.
    Requires authentication.
    """
    # Parse user_id as UUID
    user_id = UUID(current_user)
    
    # Get task via repository
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Check authorization
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task"
        )
    
    # Delete task
    await repo.delete(task_id)
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)
