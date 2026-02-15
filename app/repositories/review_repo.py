from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.review import Review

async def create_review(db: AsyncSession, review_data: dict) -> Review:
    review = Review(**review_data)
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review

async def get_review_by_id(
        db: AsyncSession, review_id: int, ) -> Review | None:
    result = await db.execute( select(Review).where(Review.id == review_id) )
    return result.scalar_one_or_none()

async def get_reviews_by_book_id(
        db: AsyncSession, book_id: int, ) -> list[Review]:
    result = await db.execute( select(Review).where(Review.book_id == book_id) )
    return result.scalars().all()

async def delete_review(
        db: AsyncSession, review_id: int, ) -> Review | None:
    review = await get_review_by_id(db, review_id)
    if not review:
        return None
    await db.delete(review)
    await db.commit()
    return review

async def get_average_rating(
    db: AsyncSession,
    book_id: int,
) -> float | None:
    result = await db.execute(
        select(func.avg(Review.rating))
        .where(Review.book_id == book_id)
    )
    avg_rating = result.scalar()
    return round(avg_rating, 2) if avg_rating else None
