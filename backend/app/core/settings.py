"""Application settings loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from fastapi import Request
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from backend.app.core.constants import (
    DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES,
    DEFAULT_NEARBY_RADIUS_METERS,
    JWT_ALGORITHM,
)


class Settings(BaseSettings):
    """Typed application settings."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Badminton Map"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "sqlite+pysqlite:///./badmispot.db"
    jwt_secret_key: str = Field(default="change-me-in-production")
    jwt_algorithm: str = JWT_ALGORITHM
    access_token_expire_minutes: int = DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES
    upload_dir: Path = Path("uploads")
    media_url_path: str = "/media"
    default_nearby_radius_meters: float = DEFAULT_NEARBY_RADIUS_METERS


@lru_cache(maxsize=1)
def _cached_settings() -> Settings:
    """Return a cached default settings instance."""

    return Settings()


def get_settings(request: Request) -> Settings:
    """Return cached application settings."""

    if hasattr(request.app.state, "settings"):
        return request.app.state.settings
    return _cached_settings()


def get_default_settings() -> Settings:
    """Return cached application settings without requiring a request."""

    return _cached_settings()
