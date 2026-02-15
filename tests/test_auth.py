import pytest


@pytest.mark.asyncio
async def test_register_and_login(client):
    # Register
    res = await client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "secret123",
        },
    )
    assert res.status_code == 200

    # Login
    res = await client.post(
        "/auth/login",
        data={
            "username": "test@example.com",
            "password": "secret123",
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert res.status_code == 200
    assert "access_token" in res.json()
