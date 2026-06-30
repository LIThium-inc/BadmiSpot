"""FastAPI dependency providers."""

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from backend.app.core.exceptions import AuthenticationError
from backend.app.core.security import get_subject_from_token
from backend.app.core.settings import Settings, get_settings
from backend.app.db.session import get_session
from backend.app.models.user import User
from backend.app.services.auth_service import AuthService
from backend.app.services.photo_service import PhotoService
from backend.app.services.review_service import ReviewService
from backend.app.services.user_service import UserService
from backend.app.services.venue_service import VenueService

bearer_scheme = HTTPBearer(auto_error=False)


def get_auth_service(
    session: Session = Depends(get_session),
    settings: Settings = Depends(get_settings),
) -> AuthService:
    """Return an auth service instance."""

    return AuthService(session, settings)


def get_user_service(session: Session = Depends(get_session)) -> UserService:
    """Return a user service instance."""

    return UserService(session)


def get_venue_service(session: Session = Depends(get_session)) -> VenueService:
    """Return a venue service instance."""

    return VenueService(session)


def get_review_service(session: Session = Depends(get_session)) -> ReviewService:
    """Return a review service instance."""

    return ReviewService(session)


def get_photo_service(
    session: Session = Depends(get_session),
    settings: Settings = Depends(get_settings),
) -> PhotoService:
    """Return a photo service instance."""

    return PhotoService(session, settings.upload_dir, settings.media_url_path)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    session: Session = Depends(get_session),
    settings: Settings = Depends(get_settings),
) -> User:
    """Resolve the authenticated user from a bearer token."""

    if credentials is None or credentials.scheme.lower() != "bearer":
        raise AuthenticationError("Missing bearer token")
    try:
        subject = get_subject_from_token(
            credentials.credentials,
            settings.jwt_secret_key,
            settings.jwt_algorithm,
        )
        user_id = int(subject)
    except (ValueError, TypeError) as exc:
        raise AuthenticationError("Invalid token subject") from exc

    return UserService(session).get_me(user_id)
