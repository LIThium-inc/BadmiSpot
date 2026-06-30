# Badminton Map

Badminton Map is a FastAPI backend for discovering badminton venues, saving venue details, leaving reviews, and managing photos.

## Stack

- Python 3.13
- FastAPI
- SQLAlchemy 2.x
- Pydantic v2
- Alembic
- PostgreSQL + PostGIS
- Docker Compose
- pytest

## Installation

1. Copy `.env.example` to `.env`.
2. Install dependencies with `pip install -e .[dev]`.
3. Start the app with Docker Compose.

## Run

```bash
docker compose up --build
```

The backend runs migrations on startup and then serves the API on `http://localhost:8000`.

## Project Structure

- `backend/app/api` - dependencies and error handlers
- `backend/app/core` - settings, constants, security, exceptions
- `backend/app/db` - SQLAlchemy base and session helpers
- `backend/app/models` - ORM models
- `backend/app/repositories` - database access layer
- `backend/app/schemas` - request and response schemas
- `backend/app/services` - business logic
- `backend/app/routers` - API routes
- `backend/alembic` - database migrations
- `backend/tests` - pytest suite

## API

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/users/me`
- `GET /api/v1/venues`
- `GET /api/v1/venues/{id}`
- `POST /api/v1/venues`
- `PATCH /api/v1/venues/{id}`
- `DELETE /api/v1/venues/{id}`
- `GET /api/v1/venues/nearby`
- `POST /api/v1/reviews`
- `GET /api/v1/venues/{id}/reviews`
- `POST /api/v1/photos`
- `GET /api/v1/venues/{id}/photos`

## Docker

`docker compose up` starts:

- `backend`
- `postgres`

