"""Photo routes."""

from fastapi import APIRouter, Depends, File, Form, UploadFile, status

from backend.app.api.deps import get_current_user, get_photo_service
from backend.app.models.user import User
from backend.app.schemas.photo import PhotoRead
from backend.app.services.photo_service import PhotoService

router = APIRouter(tags=["Photos"])


@router.post(
    "/photos",
    summary="Create photo",
    description="Register a photo URL or upload a file for a venue.",
    response_model=PhotoRead,
    status_code=status.HTTP_201_CREATED,
)
def create_photo(
    venue_id: int = Form(...),
    url: str | None = Form(default=None),
    file: UploadFile | None = File(default=None),
    _current_user: User = Depends(get_current_user),
    service: PhotoService = Depends(get_photo_service),
) -> PhotoRead:
    """Create a photo record."""

    photo = service.create_photo(venue_id=venue_id, url=url, file=file)
    return PhotoRead.model_validate(photo)


@router.get(
    "/venues/{venue_id}/photos",
    summary="List venue photos",
    description="Return all photos uploaded for the specified venue.",
    response_model=list[PhotoRead],
)
def list_photos(venue_id: int, service: PhotoService = Depends(get_photo_service)) -> list[PhotoRead]:
    """Return photos for a venue."""

    return [PhotoRead.model_validate(photo) for photo in service.list_photos(venue_id)]
