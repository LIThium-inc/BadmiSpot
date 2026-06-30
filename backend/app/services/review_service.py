"""Review service."""

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.core.exceptions import ConflictError, NotFoundError
from backend.app.models.review import Review
from backend.app.repositories.review_repository import ReviewRepository
from backend.app.repositories.venue_repository import VenueRepository
from backend.app.schemas.review import ReviewCreate
from backend.app.services.base import ServiceBase


class ReviewService(ServiceBase):
    """Handle review operations."""

    def __init__(self, session: Session) -> None:
        super().__init__(session)
        self.reviews = ReviewRepository(session)
        self.venues = VenueRepository(session)

    def create_review(self, user_id: int, payload: ReviewCreate) -> Review:
        """Create a review for a venue."""

        venue = self.venues.get_by_id(payload.venue_id)
        if venue is None:
            raise NotFoundError("Venue not found")
        if self.reviews.get_user_review_for_venue(payload.venue_id, user_id) is not None:
            raise ConflictError("You already reviewed this venue")

        review = Review(venue_id=payload.venue_id, user_id=user_id, rating=payload.rating, text=payload.text)
        try:
            self.reviews.create(review)
            self.commit()
        except IntegrityError as exc:
            self.rollback()
            raise ConflictError("Unable to create review") from exc
        return review

    def list_reviews(self, venue_id: int) -> list[Review]:
        """Return reviews for a venue."""

        venue = self.venues.get_by_id(venue_id)
        if venue is None:
            raise NotFoundError("Venue not found")
        return self.reviews.list_by_venue(venue_id)

