"""Review schemas."""

from pydantic import Field

from backend.app.core.constants import MAX_RATING, MIN_RATING
from backend.app.schemas.common import APIModel


class ReviewCreate(APIModel):
    """Payload for creating a review."""

    venue_id: int = Field(gt=0)
    rating: int = Field(ge=MIN_RATING, le=MAX_RATING)
    text: str | None = Field(default=None, max_length=10_000)


class ReviewRead(APIModel):
    """Serialized review data."""

    id: int
    venue_id: int
    user_id: int
    rating: int
    text: str | None

