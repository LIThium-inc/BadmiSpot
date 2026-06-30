"""Authentication schemas."""

from pydantic import EmailStr, Field

from backend.app.schemas.common import APIModel


class UserCreate(APIModel):
    """Payload for registering a new user."""

    email: EmailStr
    username: str = Field(min_length=3, max_length=64)
    password: str = Field(min_length=8, max_length=128)
    avatar_url: str | None = Field(default=None, max_length=500)


class UserLogin(APIModel):
    """Payload for logging in a user."""

    login: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class UserRead(APIModel):
    """Public user profile data."""

    id: int
    email: EmailStr
    username: str
    avatar_url: str | None


class TokenResponse(APIModel):
    """JWT token payload returned by auth endpoints."""

    access_token: str
    token_type: str = "bearer"
    user: UserRead

