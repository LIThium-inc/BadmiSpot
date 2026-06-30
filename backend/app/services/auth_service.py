"""Authentication service."""

from datetime import timedelta

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.core.exceptions import AuthenticationError, ConflictError
from backend.app.core.security import create_access_token, hash_password, verify_password
from backend.app.core.settings import Settings
from backend.app.models.user import User
from backend.app.repositories.user_repository import UserRepository
from backend.app.schemas.auth import UserCreate, UserLogin
from backend.app.services.base import ServiceBase


class AuthService(ServiceBase):
    """Handle user registration and authentication."""

    def __init__(self, session: Session, settings: Settings) -> None:
        super().__init__(session)
        self.settings = settings
        self.users = UserRepository(session)

    def register(self, payload: UserCreate) -> tuple[User, str]:
        """Create a user and return a JWT access token."""

        if self.users.get_by_email(payload.email) is not None:
            raise ConflictError("Email is already registered", {"field": "email"})
        if self.users.get_by_username(payload.username) is not None:
            raise ConflictError("Username is already taken", {"field": "username"})

        user = User(
            email=str(payload.email),
            username=payload.username,
            hashed_password=hash_password(payload.password),
            avatar_url=payload.avatar_url,
        )
        try:
            self.users.create(user)
            self.commit()
        except IntegrityError as exc:
            self.rollback()
            raise ConflictError("User already exists") from exc

        token = create_access_token(
            subject=str(user.id),
            secret_key=self.settings.jwt_secret_key,
            expires_delta=timedelta(minutes=self.settings.access_token_expire_minutes),
            algorithm=self.settings.jwt_algorithm,
        )
        return user, token

    def login(self, payload: UserLogin) -> tuple[User, str]:
        """Authenticate a user using email or username."""

        user = self.users.get_by_login(payload.login)
        if user is None or not verify_password(payload.password, user.hashed_password):
            raise AuthenticationError("Invalid login or password")

        token = create_access_token(
            subject=str(user.id),
            secret_key=self.settings.jwt_secret_key,
            expires_delta=timedelta(minutes=self.settings.access_token_expire_minutes),
            algorithm=self.settings.jwt_algorithm,
        )
        return user, token

    def get_current_user(self, user_id: int) -> User:
        """Resolve a user by its identifier."""

        user = self.users.get_by_id(user_id)
        if user is None:
            raise AuthenticationError("Token subject is invalid")
        return user
