"""Photo service."""

from pathlib import Path

from fastapi import UploadFile
from sqlalchemy.orm import Session

from backend.app.core.exceptions import BadRequestError, NotFoundError
from backend.app.models.photo import Photo
from backend.app.repositories.photo_repository import PhotoRepository
from backend.app.repositories.venue_repository import VenueRepository
from backend.app.utils.storage import build_public_file_url, build_unique_filename
from backend.app.services.base import ServiceBase


class PhotoService(ServiceBase):
    """Handle venue photo operations."""

    def __init__(self, session: Session, upload_dir: Path, media_url_path: str) -> None:
        super().__init__(session)
        self.photos = PhotoRepository(session)
        self.venues = VenueRepository(session)
        self.upload_dir = upload_dir
        self.media_url_path = media_url_path

    def create_photo(self, venue_id: int, url: str | None = None, file: UploadFile | None = None) -> Photo:
        """Create a photo record using either an external URL or an uploaded file."""

        venue = self.venues.get_by_id(venue_id)
        if venue is None:
            raise NotFoundError("Venue not found")

        photo_url = url
        if file is not None:
            self.upload_dir.mkdir(parents=True, exist_ok=True)
            filename = build_unique_filename(file.filename or "photo")
            file_path = self.upload_dir / filename
            with file_path.open("wb") as destination:
                destination.write(file.file.read())
            photo_url = build_public_file_url(self.media_url_path, filename)

        if photo_url is None:
            raise BadRequestError("Either url or file must be provided")

        photo = Photo(venue_id=venue_id, url=photo_url)
        self.photos.create(photo)
        self.commit()
        return photo

    def list_photos(self, venue_id: int) -> list[Photo]:
        """Return photos for a venue."""

        venue = self.venues.get_by_id(venue_id)
        if venue is None:
            raise NotFoundError("Venue not found")
        return self.photos.list_by_venue(venue_id)
