"""User routes."""

from fastapi import APIRouter, Depends

from backend.app.api.deps import get_current_user
from backend.app.models.user import User
from backend.app.schemas.auth import UserRead

router = APIRouter(prefix="/users", tags=["Users"])


@router.get(
    "/me",
    summary="Get current user",
    description="Return the profile of the authenticated user.",
    response_model=UserRead,
)
def read_me(current_user: User = Depends(get_current_user)) -> UserRead:
    """Return the authenticated user's profile."""

    return UserRead.model_validate(current_user)

