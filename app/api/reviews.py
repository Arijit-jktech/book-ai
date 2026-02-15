from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.schemas.review import ReviewCreate, ReviewResponse
from app.repositories.review_repo import (
    create_review,
    get_review_by_id,
    get_reviews_by_book_id,
    delete_review,
)
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/books",
    tags=["Reviews"],
)


@router.post(
    "/{book_id}/reviews",
    response_model=ReviewResponse,
)
async def add_review(
    book_id: int,
    review: ReviewCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    review_data = review.model_dump()
    review_data["book_id"] = book_id
    review_data["user_id"] = current_user.id

    return await create_review(db, review_data)


@router.get(
    "/{book_id}/reviews",
    response_model=List[ReviewResponse],
)
async def list_reviews_for_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
):
    return await get_reviews_by_book_id(db, book_id)


@router.get(
    "/reviews/{review_id}",
    response_model=ReviewResponse,
)
async def get_review(
    review_id: int,
    db: AsyncSession = Depends(get_db),
):
    review = await get_review_by_id(db, review_id)
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found",
        )
    return review


@router.delete(
    "/reviews/{review_id}",
    status_code=status.HTTP_200_OK,
)
async def remove_review(
    review_id: int,
    db: AsyncSession = Depends(get_db),
):
    review = await delete_review(db, review_id)
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found",
        )
    return {"message": "Review deleted successfully"}
