"""Authentication endpoint tests."""


def test_register_and_login(client) -> None:
    """Users can register and then log in with the created credentials."""

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "player@example.com",
            "username": "player",
            "password": "strong-password",
            "avatar_url": None,
        },
    )

    assert register_response.status_code == 201
    register_payload = register_response.json()
    assert register_payload["user"]["email"] == "player@example.com"
    assert register_payload["access_token"]

    login_response = client.post(
        "/api/v1/auth/login",
        json={"login": "player", "password": "strong-password"},
    )

    assert login_response.status_code == 200
    login_payload = login_response.json()
    assert login_payload["access_token"]
    assert login_payload["user"]["username"] == "player"
