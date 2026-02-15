import pytest


@pytest.mark.asyncio
async def test_create_and_get_book(client, auth_headers):
    # Create book
    res = await client.post(
        "/books/add_book",
        json={"title": "Dune", "author": "Frank Herbert"},
        headers=auth_headers,
    )
    assert res.status_code == 200
    book_id = res.json()["id"]

    # Get book
    res = await client.get(
        f"/books/{book_id}",
        headers=auth_headers,
    )
    assert res.status_code == 200
    assert res.json()["title"] == "Dune"


@pytest.mark.asyncio
async def test_update_book(client, auth_headers):
    res = await client.post(
        "/books/add_book",
        json={"title": "Old", "author": "Author"},
        headers=auth_headers,
    )
    book_id = res.json()["id"]

    res = await client.put(
        f"/books/{book_id}",
        json={"title": "New"},
        headers=auth_headers,
    )
    assert res.status_code == 200
    assert res.json()["title"] == "New"
