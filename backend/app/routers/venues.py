"""Venue routes."""

from fastapi import APIRouter, Depends, Query, Response, status

from backend.app.api.deps import get_current_user, get_venue_service
from backend.app.models.user import User
from backend.app.schemas.venue import NearbyQuery, NearbyVenueRead, VenueCreate, VenueRead, VenueUpdate
from backend.app.services.venue_service import VenueService

router = APIRouter(prefix="/venues", tags=["Venues"])


@router.get(
    "/nearby",
    summary="Find nearby venues",
    description="Return badminton venues sorted by distance from the provided coordinate.",
    response_model=list[NearbyVenueRead],
)
def read_nearby_venues(
    latitude: float = Query(ge=-90.0, le=90.0),
    longitude: float = Query(ge=-180.0, le=180.0),
    radius: float = Query(default=5000.0, gt=0.0),
    service: VenueService = Depends(get_venue_service),
) -> list[NearbyVenueRead]:
    """Return venues near a coordinate."""

    venues = service.list_nearby(NearbyQuery(latitude=latitude, longitude=longitude, radius=radius))
    return [NearbyVenueRead.model_validate(venue) for venue in venues]


@router.get(
    "",
    summary="List venues",
    description="Return all venues with aggregate statistics.",
    response_model=list[VenueRead],
)
def list_venues(service: VenueService = Depends(get_venue_service)) -> list[VenueRead]:
    """Return all venues."""

    return [VenueRead.model_validate(venue) for venue in service.list_venues()]


@router.get(
    "/{venue_id}",
    summary="Get venue",
    description="Return a venue with aggregate statistics.",
    response_model=VenueRead,
)
def get_venue(venue_id: int, service: VenueService = Depends(get_venue_service)) -> VenueRead:
    """Return a single venue."""

    return VenueRead.model_validate(service.get_venue(venue_id))


@router.post(
    "",
    summary="Create venue",
    description="Create a new venue owned by the authenticated user.",
    response_model=VenueRead,
    status_code=status.HTTP_201_CREATED,
)
def create_venue(
    payload: VenueCreate,
    current_user: User = Depends(get_current_user),
    service: VenueService = Depends(get_venue_service),
) -> VenueRead:
    """Create a venue for the current user."""

    return VenueRead.model_validate(service.create_venue(current_user.id, payload))


@router.patch(
    "/{venue_id}",
    summary="Update venue",
    description="Update a venue when the authenticated user is the creator.",
    response_model=VenueRead,
)
def update_venue(
    venue_id: int,
    payload: VenueUpdate,
    current_user: User = Depends(get_current_user),
    service: VenueService = Depends(get_venue_service),
) -> VenueRead:
    """Update an existing venue."""

    return VenueRead.model_validate(service.update_venue(venue_id, current_user.id, payload))


@router.delete(
    "/{venue_id}",
    summary="Delete venue",
    description="Delete a venue when the authenticated user is the creator.",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_venue(
    venue_id: int,
    current_user: User = Depends(get_current_user),
    service: VenueService = Depends(get_venue_service),
) -> Response:
    """Delete a venue."""

    service.delete_venue(venue_id, current_user.id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

