"""API v1 router aggregation"""

from fastapi import APIRouter

from app.api.v1.endpoints import tasks


api_router = APIRouter()

# Include task routes
api_router.include_router(tasks.router, tags=["tasks"])
