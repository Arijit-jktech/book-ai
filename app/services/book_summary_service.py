from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.repositories.book_repo import get_book_by_id
from app.repositories.review_repo import (
    get_reviews_by_book_id,
    get_average_rating,
)
from app.services.review_summary_service import generate_review_summary


async def get_book_summary_service(
    db: AsyncSession,
    book_id: int,
):
    book = await get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    reviews = await get_reviews_by_book_id(db, book_id)
    review_texts = [
        r.review_text for r in reviews if r.review_text
    ]

    avg_rating = await get_average_rating(db, book_id)
    review_summary = await generate_review_summary(review_texts)

    return {
        "book_id": book.id,
        "title": book.title,
        "author": book.author,
        "summary": book.summary,
        "average_rating": avg_rating,
        "review_summary": review_summary,
    }
