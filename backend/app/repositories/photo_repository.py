"""Photo repository."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.photo import Photo


class PhotoRepository:
    """Persist and fetch photo records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, photo: Photo) -> Photo:
        """Persist a photo record."""

        self.session.add(photo)
        self.session.flush()
        return photo

    def list_by_venue(self, venue_id: int) -> list[Photo]:
        """Return all photos for a venue ordered from newest to oldest."""

        statement = select(Photo).where(Photo.venue_id == venue_id).order_by(Photo.created_at.desc())
        return list(self.session.execute(statement).scalars().all())

