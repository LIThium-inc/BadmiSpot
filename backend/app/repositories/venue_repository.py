"""Venue repository."""

from collections.abc import Iterable

from geoalchemy2.types import Geography
from sqlalchemy import cast, func, select
from sqlalchemy.orm import Session

from backend.app.models.photo import Photo
from backend.app.models.review import Review
from backend.app.models.venue import Venue
from backend.app.utils.geo import haversine_distance_meters


class VenueRepository:
    """Persist and fetch venue records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, venue: Venue) -> Venue:
        """Persist a new venue."""

        self.session.add(venue)
        self.session.flush()
        return venue

    def get_by_id(self, venue_id: int) -> Venue | None:
        """Return a venue with computed statistics."""

        return self._fetch_single(select(Venue).where(Venue.id == venue_id))

    def list_all(self) -> list[Venue]:
        """Return all venues with computed statistics."""

        statement = select(Venue).order_by(Venue.created_at.desc())
        return list(self._fetch_many(statement))

    def update(self, venue: Venue) -> Venue:
        """Persist changes to an existing venue."""

        self.session.flush()
        return venue

    def delete(self, venue: Venue) -> None:
        """Delete a venue from the database."""

        self.session.delete(venue)
        self.session.flush()

    def list_nearby(self, latitude: float, longitude: float, radius_meters: float) -> list[Venue]:
        """Return venues ordered by distance from a coordinate."""

        if self.session.bind is not None and self.session.bind.dialect.name == "postgresql":
            distance_expression = func.ST_DistanceSphere(
                Venue.location,
                func.ST_SetSRID(func.ST_MakePoint(longitude, latitude), 4326),
            ).label("distance_meters")
            statement = (
                select(Venue, distance_expression)
                .where(
                    func.ST_DWithin(
                        cast(Venue.location, Geography),
                        cast(func.ST_SetSRID(func.ST_MakePoint(longitude, latitude), 4326), Geography),
                        radius_meters,
                    )
                )
                .order_by(distance_expression.asc())
            )
            return list(self._fetch_many(statement, distance_column="distance_meters"))

        venues = self.list_all()
        nearby_venues = []
        for venue in venues:
            distance = haversine_distance_meters(latitude, longitude, venue.latitude, venue.longitude)
            if distance <= radius_meters:
                venue.distance_meters = distance
                nearby_venues.append(venue)
        nearby_venues.sort(key=lambda item: item.distance_meters or 0.0)
        return nearby_venues

    def _fetch_single(self, statement) -> Venue | None:
        row = self.session.execute(statement).scalar_one_or_none()
        if row is None:
            return None
        return self._attach_statistics([row])[0]

    def _fetch_many(self, statement, distance_column: str | None = None) -> Iterable[Venue]:
        rows = self.session.execute(statement).all()
        return self._attach_statistics(rows, distance_column=distance_column)

    def _attach_statistics(self, rows, distance_column: str | None = None) -> list[Venue]:
        venue_ids = [row.id if isinstance(row, Venue) else row[0].id for row in rows]
        if not venue_ids:
            return []

        review_counts = dict(
            self.session.execute(
                select(Review.venue_id, func.count(Review.id)).where(Review.venue_id.in_(venue_ids)).group_by(Review.venue_id)
            ).all()
        )
        photo_counts = dict(
            self.session.execute(
                select(Photo.venue_id, func.count(Photo.id)).where(Photo.venue_id.in_(venue_ids)).group_by(Photo.venue_id)
            ).all()
        )
        rating_averages = dict(
            self.session.execute(
                select(Review.venue_id, func.avg(Review.rating)).where(Review.venue_id.in_(venue_ids)).group_by(Review.venue_id)
            ).all()
        )

        venues: list[Venue] = []
        for row in rows:
            venue = row if isinstance(row, Venue) else row[0]
            distance_value = row[1] if not isinstance(row, Venue) and len(row) > 1 else None
            venue.reviews_count = int(review_counts.get(venue.id, 0))
            venue.photos_count = int(photo_counts.get(venue.id, 0))
            average_rating = rating_averages.get(venue.id)
            venue.average_rating = float(average_rating) if average_rating is not None else None
            if distance_column is not None and distance_value is not None:
                venue.distance_meters = float(distance_value)
            venues.append(venue)
        return venues
