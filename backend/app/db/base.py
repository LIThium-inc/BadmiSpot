"""Declarative base and model import helpers."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""


def import_models() -> None:
    """Import model modules so SQLAlchemy can register metadata."""

    from backend.app import models  # noqa: F401

