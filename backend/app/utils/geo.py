"""Geospatial helpers."""

from math import asin, cos, radians, sin, sqrt


def haversine_distance_meters(latitude_1: float, longitude_1: float, latitude_2: float, longitude_2: float) -> float:
    """Compute the great-circle distance between two coordinates in meters."""

    earth_radius_meters = 6_371_000.0
    lat1_rad = radians(latitude_1)
    lat2_rad = radians(latitude_2)
    delta_lat = radians(latitude_2 - latitude_1)
    delta_lon = radians(longitude_2 - longitude_1)
    a = sin(delta_lat / 2) ** 2 + cos(lat1_rad) * cos(lat2_rad) * sin(delta_lon / 2) ** 2
    return 2 * earth_radius_meters * asin(sqrt(a))

