from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.schemas.book import BookCreate, BookUpdate
from app.services.summary_service import generate_book_metadata
from app.repositories import book_repo
from app.models.book import Book
from app.models.user import User


async def create_book_service(
    db: AsyncSession,
    book: BookCreate,
    user: User
) -> Book:
    metadata = await generate_book_metadata(
        title=book.title,
        author=book.author,
    )

    book = Book(
        title=book.title,
        author=book.author,
        genre=metadata["genre"],
        year_published=metadata["year_published"],
        summary=metadata["summary"],
        created_by=user.id,
    )

    return await book_repo.create_book(db, book)


async def update_book_service(
    db: AsyncSession,
    book_id: int,
    update_data: BookUpdate,
    current_user: User,
) -> Book:
    book = await book_repo.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if current_user.role != "admin" and book.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to update this book",
        )

    return await book_repo.update_book_by_id(
        db,
        book_id,
        update_data.model_dump(exclude_unset=True),
    )


async def delete_book_service(
    db: AsyncSession,
    book_id: int,
    current_user: User,
):
    book = await book_repo.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if current_user.role != "admin" and book.created_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to delete this book",
        )

    await book_repo.delete_book(db, book_id)
