"""Pytest fixtures for the backend test suite."""

from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.app.core.settings import Settings
from backend.app.db.base import Base, import_models
from backend.main import create_app


@pytest.fixture()
def app(tmp_path: Path):
    """Return a FastAPI application configured for SQLite tests."""

    settings = Settings(
        database_url="sqlite+pysqlite:///:memory:",
        jwt_secret_key="test-secret",
        upload_dir=tmp_path / "uploads",
        media_url_path="/media",
    )
    test_app = create_app(settings)
    import_models()
    Base.metadata.create_all(bind=test_app.state.engine)
    return test_app


@pytest.fixture()
def client(app) -> Generator[TestClient, None, None]:
    """Return a TestClient bound to the test application."""

    with TestClient(app) as test_client:
        yield test_client

