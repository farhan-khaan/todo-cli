"""FastAPI dependencies for authentication and database"""

from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.core.security import get_current_user_id
from app.core.exceptions import UnauthorizedException


# HTTP Bearer token scheme
security = HTTPBearer()


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
) -> str:
    """
    Dependency to get current authenticated user from JWT token.
    
    Extracts and validates JWT from Authorization header.
    
    Args:
        credentials: HTTP Authorization credentials
        
    Returns:
        User ID as string
        
    Raises:
        HTTPException: 401 if token is invalid
    """
    token = credentials.credentials
    
    try:
        user_id = get_current_user_id(token)
        return user_id
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


# Type alias for dependency injection
CurrentUser = Annotated[str, Depends(get_current_user)]
DatabaseSession = Annotated[AsyncSession, Depends(get_session)]
