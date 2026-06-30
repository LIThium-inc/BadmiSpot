"""Shared service helpers."""

from sqlalchemy.orm import Session


class ServiceBase:
    """Base class for services with a database session."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def commit(self) -> None:
        """Persist the current transaction."""

        self.session.commit()

    def rollback(self) -> None:
        """Rollback the current transaction."""

        self.session.rollback()

