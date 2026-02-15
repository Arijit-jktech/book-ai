import pytest


@pytest.mark.asyncio
async def test_add_and_list_reviews(client, auth_headers):
    book = await client.post(
        "/books/add_book",
        json={"title": "Book", "author": "Author"},
        headers=auth_headers,
    )
    book_id = book.json()["id"]

    res = await client.post(
        f"/books/{book_id}/reviews",
        json={"review_text": "Great!", "rating": 5},
        headers=auth_headers,
    )
    assert res.status_code == 200

    res = await client.get(
        f"/books/{book_id}/reviews",
        headers=auth_headers,
    )
    assert res.status_code == 200
    assert len(res.json()) == 1
