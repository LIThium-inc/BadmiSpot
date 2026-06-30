"""Review repository."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.review import Review


class ReviewRepository:
    """Persist and fetch review records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, review: Review) -> Review:
        """Persist a review."""

        self.session.add(review)
        self.session.flush()
        return review

    def list_by_venue(self, venue_id: int) -> list[Review]:
        """Return all reviews for a venue ordered from newest to oldest."""

        statement = select(Review).where(Review.venue_id == venue_id).order_by(Review.created_at.desc())
        return list(self.session.execute(statement).scalars().all())

    def get_user_review_for_venue(self, venue_id: int, user_id: int) -> Review | None:
        """Return a review for the given venue and user if it exists."""

        statement = select(Review).where(Review.venue_id == venue_id, Review.user_id == user_id)
        return self.session.execute(statement).scalar_one_or_none()

