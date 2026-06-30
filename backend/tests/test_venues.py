"""Venue endpoint tests."""


def _auth_headers(client) -> dict[str, str]:
    """Register a user and return bearer authorization headers."""

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "owner@example.com",
            "username": "owner",
            "password": "strong-password",
            "avatar_url": None,
        },
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_and_get_venue(client) -> None:
    """Authenticated users can create a venue and fetch it back."""

    headers = _auth_headers(client)
    create_response = client.post(
        "/api/v1/venues",
        json={
            "name": "Central Hall",
            "description": "Indoor badminton center",
            "address": "Moscow, Test Street 1",
            "latitude": 55.751244,
            "longitude": 37.618423,
        },
        headers=headers,
    )

    assert create_response.status_code == 201
    payload = create_response.json()
    venue_id = payload["id"]
    assert payload["average_rating"] is None
    assert payload["reviews_count"] == 0
    assert payload["photos_count"] == 0

    get_response = client.get(f"/api/v1/venues/{venue_id}")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "Central Hall"


def test_nearby_venues(client) -> None:
    """Nearby search returns venues ordered by distance."""

    headers = _auth_headers(client)
    client.post(
        "/api/v1/venues",
        json={
            "name": "Nearby Hall",
            "description": None,
            "address": "Moscow, Near Street 1",
            "latitude": 55.751244,
            "longitude": 37.618423,
        },
        headers=headers,
    )
    client.post(
        "/api/v1/venues",
        json={
            "name": "Far Hall",
            "description": None,
            "address": "Saint Petersburg, Far Street 2",
            "latitude": 59.93863,
            "longitude": 30.31413,
        },
        headers=headers,
    )

    response = client.get(
        "/api/v1/venues/nearby",
        params={"latitude": 55.751244, "longitude": 37.618423, "radius": 2000},
    )

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert payload[0]["name"] == "Nearby Hall"
    assert payload[0]["distance_meters"] >= 0

