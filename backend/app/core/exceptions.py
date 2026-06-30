"""Domain-specific exceptions."""


class AppError(Exception):
    """Base class for application errors."""

    default_message = "Application error"

    def __init__(self, message: str | None = None, details: dict[str, object] | None = None) -> None:
        super().__init__(message or self.default_message)
        self.message = message or self.default_message
        self.details = details or {}


class NotFoundError(AppError):
    """Raised when a record cannot be found."""

    default_message = "Resource not found"


class ConflictError(AppError):
    """Raised when a record violates a uniqueness or state constraint."""

    default_message = "Conflict"


class BadRequestError(AppError):
    """Raised when the input payload is incomplete or inconsistent."""

    default_message = "Bad request"


class PermissionDeniedError(AppError):
    """Raised when a user is not allowed to perform an operation."""

    default_message = "Permission denied"


class AuthenticationError(AppError):
    """Raised when credentials or tokens are invalid."""

    default_message = "Invalid credentials"
