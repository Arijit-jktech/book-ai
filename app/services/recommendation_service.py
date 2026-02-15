from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.book_repo import get_recommended_books


async def get_recommendations_service(
    db: AsyncSession,
    *,
    user_id: int,
    genre: str | None,
    limit: int = 5,
):
    rows = await get_recommended_books(
        db,
        genre=genre,
        exclude_user_id=user_id,
        limit=limit,
    )

    recommendations = []
    for book, avg_rating in rows:
        recommendations.append(
            {
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "genre": book.genre,
                "average_rating": round(avg_rating, 2)
                if avg_rating
                else None,
            }
        )

    return recommendations
