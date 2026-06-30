"""Application entrypoint."""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.app.api.errors import register_error_handlers
from backend.app.api.v1.router import api_router
from backend.app.core.settings import Settings, get_default_settings, get_settings
from backend.app.db.session import create_engine_and_session_factory


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build and configure the FastAPI application."""

    resolved_settings = settings or get_default_settings()
    app = FastAPI(title=resolved_settings.app_name, version="0.1.0")

    engine, session_factory = create_engine_and_session_factory(resolved_settings)
    app.state.engine = engine
    app.state.session_factory = session_factory
    app.state.settings = resolved_settings
    resolved_settings.upload_dir.mkdir(parents=True, exist_ok=True)
    app.mount(resolved_settings.media_url_path, StaticFiles(directory=str(resolved_settings.upload_dir)), name="media")
    app.include_router(api_router, prefix=resolved_settings.api_v1_prefix)
    register_error_handlers(app)
    return app


app = create_app()
