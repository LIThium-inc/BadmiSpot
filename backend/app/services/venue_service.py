"""Venue service."""

from geoalchemy2.elements import WKTElement
from sqlalchemy.orm import Session

from backend.app.core.exceptions import NotFoundError, PermissionDeniedError
from backend.app.models.venue import Venue
from backend.app.repositories.venue_repository import VenueRepository
from backend.app.schemas.venue import NearbyQuery, VenueCreate, VenueUpdate
from backend.app.services.base import ServiceBase


class VenueService(ServiceBase):
    """Handle venue operations and authorization."""

    def __init__(self, session: Session) -> None:
        super().__init__(session)
        self.venues = VenueRepository(session)

    def list_venues(self) -> list[Venue]:
        """Return all venues."""

        return self.venues.list_all()

    def get_venue(self, venue_id: int) -> Venue:
        """Return a venue by identifier."""

        venue = self.venues.get_by_id(venue_id)
        if venue is None:
            raise NotFoundError("Venue not found")
        return venue

    def create_venue(self, creator_id: int, payload: VenueCreate) -> Venue:
        """Create a venue owned by the given user."""

        venue = Venue(
            name=payload.name,
            description=payload.description,
            address=payload.address,
            latitude=payload.latitude,
            longitude=payload.longitude,
            created_by=creator_id,
            location=WKTElement(f"POINT({payload.longitude} {payload.latitude})", srid=4326),
        )
        self.venues.create(venue)
        self.commit()
        return venue

    def update_venue(self, venue_id: int, user_id: int, payload: VenueUpdate) -> Venue:
        """Update a venue when the caller is the creator."""

        venue = self.get_venue(venue_id)
        self._ensure_owner(venue, user_id)

        if payload.name is not None:
            venue.name = payload.name
        if payload.description is not None:
            venue.description = payload.description
        if payload.address is not None:
            venue.address = payload.address
        if payload.latitude is not None:
            venue.latitude = payload.latitude
        if payload.longitude is not None:
            venue.longitude = payload.longitude
        if payload.latitude is not None or payload.longitude is not None:
            venue.location = WKTElement(f"POINT({venue.longitude} {venue.latitude})", srid=4326)

        self.venues.update(venue)
        self.commit()
        return venue

    def delete_venue(self, venue_id: int, user_id: int) -> None:
        """Delete a venue when the caller is the creator."""

        venue = self.get_venue(venue_id)
        self._ensure_owner(venue, user_id)
        self.venues.delete(venue)
        self.commit()

    def list_nearby(self, query: NearbyQuery) -> list[Venue]:
        """Return venues near a coordinate ordered by distance."""

        return self.venues.list_nearby(query.latitude, query.longitude, query.radius)

    def _ensure_owner(self, venue: Venue, user_id: int) -> None:
        """Validate that the current user owns the venue."""

        if venue.created_by != user_id:
            raise PermissionDeniedError("You can only modify your own venue")

