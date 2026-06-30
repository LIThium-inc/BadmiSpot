"""Authentication routes."""

from fastapi import APIRouter, Depends, status

from backend.app.api.deps import get_auth_service
from backend.app.schemas.auth import TokenResponse, UserCreate, UserLogin, UserRead
from backend.app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register",
    summary="Register a new user",
    description="Create a user account and return a JWT access token.",
    response_model=TokenResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(payload: UserCreate, service: AuthService = Depends(get_auth_service)) -> TokenResponse:
    """Register a user and return authentication data."""

    user, token = service.register(payload)
    return TokenResponse(access_token=token, user=UserRead.model_validate(user))


@router.post(
    "/login",
    summary="Log in",
    description="Authenticate by email or username and return a JWT access token.",
    response_model=TokenResponse,
)
def login_user(payload: UserLogin, service: AuthService = Depends(get_auth_service)) -> TokenResponse:
    """Authenticate a user and return authentication data."""

    user, token = service.login(payload)
    return TokenResponse(access_token=token, user=UserRead.model_validate(user))
