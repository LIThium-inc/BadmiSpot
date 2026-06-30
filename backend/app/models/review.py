"""Review model."""

from sqlalchemy import ForeignKey, Index, Integer, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.core.constants import MAX_RATING, MIN_RATING
from backend.app.db.base import Base
from backend.app.models.base import TimestampMixin


class Review(TimestampMixin, Base):
    """User review for a venue."""

    __tablename__ = "reviews"
    __table_args__ = (
        UniqueConstraint("venue_id", "user_id", name="uq_reviews_venue_user"),
        Index("ix_reviews_venue_id_created_at", "venue_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    venue_id: Mapped[int] = mapped_column(ForeignKey("venues.id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    text: Mapped[str | None] = mapped_column(Text, nullable=True)

    venue = relationship("Venue", back_populates="reviews")
    user = relationship("User", back_populates="reviews")

    @staticmethod
    def validate_rating(rating: int) -> bool:
        """Return ``True`` when the rating is inside the allowed range."""

        return MIN_RATING <= rating <= MAX_RATING
