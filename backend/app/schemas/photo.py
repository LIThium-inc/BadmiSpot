"""Photo schemas."""

from pydantic import Field

from backend.app.schemas.common import APIModel


class PhotoCreate(APIModel):
    """Payload for registering a photo."""

    venue_id: int = Field(gt=0)
    url: str | None = Field(default=None, max_length=500)


class PhotoRead(APIModel):
    """Serialized photo data."""

    id: int
    venue_id: int
    url: str

