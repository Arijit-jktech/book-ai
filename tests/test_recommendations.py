import pytest


@pytest.mark.asyncio
async def test_recommendations(client, auth_headers):
    await client.post(
        "/books/add_book",
        json={"title": "Book 1", "author": "Author"},
        headers=auth_headers,
    )

    res = await client.get(
        "/recommendations",
        headers=auth_headers,
    )
    assert res.status_code == 200
    assert isinstance(res.json(), list)
