"""User repository."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.user import User


class UserRepository:
    """Persist and fetch user records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(self, user_id: int) -> User | None:
        """Return a user by primary key."""

        return self.session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        """Return a user matching the given email."""

        statement = select(User).where(User.email == email)
        return self.session.execute(statement).scalar_one_or_none()

    def get_by_username(self, username: str) -> User | None:
        """Return a user matching the given username."""

        statement = select(User).where(User.username == username)
        return self.session.execute(statement).scalar_one_or_none()

    def get_by_login(self, login: str) -> User | None:
        """Return a user by either email or username."""

        statement = select(User).where((User.email == login) | (User.username == login))
        return self.session.execute(statement).scalar_one_or_none()

    def create(self, user: User) -> User:
        """Persist a new user."""

        self.session.add(user)
        self.session.flush()
        return user

