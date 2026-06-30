"""User service."""

from sqlalchemy.orm import Session

from backend.app.core.exceptions import AuthenticationError
from backend.app.models.user import User
from backend.app.repositories.user_repository import UserRepository
from backend.app.services.base import ServiceBase


class UserService(ServiceBase):
    """Handle user profile operations."""

    def __init__(self, session: Session) -> None:
        super().__init__(session)
        self.users = UserRepository(session)

    def get_me(self, user_id: int) -> User:
        """Return the authenticated user profile."""

        user = self.users.get_by_id(user_id)
        if user is None:
            raise AuthenticationError("User not found")
        return user
