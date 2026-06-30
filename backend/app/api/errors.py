"""Application error handlers."""

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from backend.app.core.exceptions import (
    AppError,
    AuthenticationError,
    BadRequestError,
    ConflictError,
    NotFoundError,
    PermissionDeniedError,
)


def register_error_handlers(app: FastAPI) -> None:
    """Register uniform JSON error handlers on the application."""

    @app.exception_handler(AppError)
    async def handle_app_error(_: Request, exc: AppError) -> JSONResponse:
        """Convert domain errors to the shared response envelope."""

        status_code = 400
        if isinstance(exc, AuthenticationError):
            status_code = 401
        elif isinstance(exc, PermissionDeniedError):
            status_code = 403
        elif isinstance(exc, NotFoundError):
            status_code = 404
        elif isinstance(exc, ConflictError):
            status_code = 409
        elif isinstance(exc, BadRequestError):
            status_code = 400
        return JSONResponse(
            status_code=status_code,
            content={"error": True, "message": exc.message, "details": exc.details},
        )

    @app.exception_handler(HTTPException)
    async def handle_http_exception(_: Request, exc: HTTPException) -> JSONResponse:
        """Normalize FastAPI HTTP exceptions to the shared response envelope."""

        details = exc.detail if isinstance(exc.detail, dict) else {}
        if isinstance(exc.detail, dict) and "message" in exc.detail:
            message = str(exc.detail["message"])
        else:
            message = str(exc.detail)
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": True, "message": message, "details": details},
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        """Normalize request validation errors to the shared response envelope."""

        return JSONResponse(
            status_code=422,
            content={"error": True, "message": "Validation failed", "details": {"errors": exc.errors()}},
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(_: Request, exc: Exception) -> JSONResponse:
        """Return a stable envelope for unexpected server failures."""

        return JSONResponse(
            status_code=500,
            content={"error": True, "message": "Internal server error", "details": {}},
        )
