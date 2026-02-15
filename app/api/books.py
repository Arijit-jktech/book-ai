from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.schemas.book import BookCreate, BookResponse, BookUpdate
from app.services.book_service import (
    create_book_service,
    update_book_service,
    delete_book_service,
)
from app.repositories import book_repo
from app.core.dependencies import get_current_user
from app.models.user import User
from app.services.book_summary_service import get_book_summary_service

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/add_book", response_model=BookResponse)
async def add_book(
    request: BookCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_book_service(
        db=db,
        book=request,
        user=current_user,
    )


@router.get("/", response_model=List[BookResponse])
async def list_books(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role == "admin":
        return await book_repo.get_all_books(db)

    return await book_repo.get_books_for_user(
        db=db,
        user_id=current_user.id,
    )


@router.get("/{book_id}", response_model=BookResponse)
async def get_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    book = await book_repo.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if current_user.role != "admin" and book.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")

    return book


@router.put("/{book_id}", response_model=BookResponse)
async def update_book(
    book_id: int,
    payload: BookUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await update_book_service(
        db=db,
        book_id=book_id,
        update_data=payload,
        current_user=current_user,
    )


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_book_service(
        db=db,
        book_id=book_id,
        current_user=current_user,
    )

@router.get("/{book_id}/summary")
async def get_book_summary(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_book_summary_service(db, book_id)