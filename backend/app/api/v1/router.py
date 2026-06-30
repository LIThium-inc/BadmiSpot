"""Versioned API router."""

from fastapi import APIRouter

from backend.app.routers.auth import router as auth_router
from backend.app.routers.photos import router as photos_router
from backend.app.routers.reviews import router as reviews_router
from backend.app.routers.users import router as users_router
from backend.app.routers.venues import router as venues_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(venues_router)
api_router.include_router(reviews_router)
api_router.include_router(photos_router)

