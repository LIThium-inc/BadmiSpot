"""Database engine and session factory helpers."""

from collections.abc import Generator

from fastapi import Request
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.core.settings import Settings


def create_engine_and_session_factory(settings: Settings) -> tuple[Engine, sessionmaker[Session]]:
    """Build a SQLAlchemy engine and session factory for the supplied settings."""

    engine_kwargs: dict[str, object] = {"future": True, "pool_pre_ping": True}
    if settings.database_url.startswith("sqlite"):
        engine_kwargs["connect_args"] = {"check_same_thread": False}
        if settings.database_url.endswith(":memory:"):
            engine_kwargs["poolclass"] = StaticPool
    engine = create_engine(settings.database_url, **engine_kwargs)
    session_factory = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    return engine, session_factory


def get_session(request: Request) -> Generator[Session, None, None]:
    """Yield a database session from the FastAPI application state."""

    session_factory = request.app.state.session_factory
    session: Session = session_factory()
    try:
        yield session
    finally:
        session.close()

