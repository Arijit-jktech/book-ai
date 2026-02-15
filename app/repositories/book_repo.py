from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, func, text
from app.models.book import Book
from sqlalchemy.orm import selectinload
from app.models.review import Review


async def create_book(db: AsyncSession, book: Book):
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book


async def get_all_books(db: AsyncSession):
    result = await db.execute(select(Book))
    return result.scalars().all()

async def get_all_books_with_users(db: AsyncSession):
    result = await db.execute(
        select(Book).options(selectinload(Book.creator))
    )
    return result.scalars().all()

async def get_books_for_user(
    db: AsyncSession,
    user_id: int,
):
    result = await db.execute(
        select(Book).where(Book.created_by == user_id)
    )
    return result.scalars().all()

async def get_book_by_id(db: AsyncSession, book_id: int):
    result = await db.execute(
        select(Book).where(Book.id == book_id)
    )
    return result.scalar_one_or_none()


async def delete_book(db: AsyncSession, book_id: int):
    book = await get_book_by_id(db, book_id)
    if not book:
        return None

    await db.delete(book)
    await db.commit()
    return book

async def truncate_books_table(db: AsyncSession):
    await db.execute(text("TRUNCATE TABLE books RESTART IDENTITY CASCADE"))
    await db.commit()

async def update_book_by_id(
    db: AsyncSession,
    book_id: int,
    update_data: dict,
) -> Book | None:
    result = await db.execute(
        select(Book).where(Book.id == book_id)
    )
    book = result.scalar_one_or_none()

    if not book:
        return None

    for field, value in update_data.items():
        setattr(book, field, value)

    await db.commit()
    await db.refresh(book)
    return book

async def get_recommended_books(
    db: AsyncSession,
    *,
    genre: str | None,
    exclude_user_id: int,
    limit: int = 5,
):
    stmt = (
        select(
            Book,
            func.avg(Review.rating).label("avg_rating"),
        )
        .outerjoin(Review, Review.book_id == Book.id)
        .group_by(Book.id)
        .order_by(func.avg(Review.rating).desc().nullslast())
        .limit(limit)
    )

    if genre:
        stmt = stmt.where(Book.genre == genre)

    stmt = stmt.where(Book.created_by != exclude_user_id)

    result = await db.execute(stmt)
    return result.all()