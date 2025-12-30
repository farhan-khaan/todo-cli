"""Custom exceptions for the application"""


class UnauthorizedException(Exception):
    """Raised when user is not authorized"""
    pass


class ForbiddenException(Exception):
    """Raised when user doesn't have permission"""
    pass


class NotFoundException(Exception):
    """Raised when resource is not found"""
    pass


class ValidationException(Exception):
    """Raised when validation fails"""
    pass


class DatabaseException(Exception):
    """Raised when database operation fails"""
    pass
