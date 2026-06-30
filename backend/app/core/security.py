"""Security utilities for password hashing and JWT handling."""

from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from backend.app.core.constants import JWT_ALGORITHM

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Return a secure hash for the given password."""

    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Check whether the provided password matches the stored hash."""

    return pwd_context.verify(password, hashed_password)


def create_access_token(
    subject: str,
    secret_key: str,
    expires_delta: timedelta,
    algorithm: str = JWT_ALGORITHM,
) -> str:
    """Create a signed JWT access token."""

    expire = datetime.now(tz=UTC) + expires_delta
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, secret_key, algorithm=algorithm)


def decode_token(token: str, secret_key: str, algorithm: str = JWT_ALGORITHM) -> dict[str, Any]:
    """Decode and validate a JWT token."""

    return jwt.decode(token, secret_key, algorithms=[algorithm])


def get_subject_from_token(token: str, secret_key: str, algorithm: str = JWT_ALGORITHM) -> str:
    """Extract the subject claim from a JWT token."""

    payload = decode_token(token, secret_key, algorithm)
    subject = payload.get("sub")
    if not isinstance(subject, str) or not subject:
        raise JWTError("Token subject is missing")
    return subject
