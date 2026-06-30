"""Venue schemas."""

from pydantic import Field, field_validator

from backend.app.core.constants import DEFAULT_NEARBY_RADIUS_METERS, MAX_NEARBY_RADIUS_METERS
from backend.app.schemas.common import APIModel


class VenueCreate(APIModel):
    """Payload for creating a venue."""

    name: str = Field(min_length=2, max_length=255)
    description: str | None = Field(default=None, max_length=10_000)
    address: str = Field(min_length=3, max_length=500)
    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)


class VenueUpdate(APIModel):
    """Payload for updating a venue."""

    name: str | None = Field(default=None, min_length=2, max_length=255)
    description: str | None = Field(default=None, max_length=10_000)
    address: str | None = Field(default=None, min_length=3, max_length=500)
    latitude: float | None = Field(default=None, ge=-90.0, le=90.0)
    longitude: float | None = Field(default=None, ge=-180.0, le=180.0)


class VenueRead(APIModel):
    """Venue payload returned by the API."""

    id: int
    name: str
    description: str | None
    address: str
    latitude: float
    longitude: float
    created_by: int
    average_rating: float | None = None
    reviews_count: int = 0
    photos_count: int = 0


class NearbyVenueRead(VenueRead):
    """Venue payload enriched with distance information."""

    distance_meters: float


class NearbyQuery(APIModel):
    """Search payload for nearby venue lookups."""

    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)
    radius: float = Field(default=DEFAULT_NEARBY_RADIUS_METERS, gt=0.0)

    @field_validator("radius")
    @classmethod
    def validate_radius(cls, value: float) -> float:
        """Keep the radius inside a production-friendly limit."""

        return min(value, MAX_NEARBY_RADIUS_METERS)
