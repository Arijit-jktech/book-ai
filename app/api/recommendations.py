from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.schemas.recommendation import RecommendationResponse
from app.services.recommendation_service import (
    get_recommendations_service,
)
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="",
    tags=["Recommendations"],
)


@router.get(
    "/recommendations",
    response_model=List[RecommendationResponse],
)
async def get_recommendations(
    genre: Optional[str] = Query(
        None,
        description="Preferred genre",
    ),
    limit: int = Query(5, ge=1, le=20),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_recommendations_service(
        db=db,
        user_id=current_user.id,
        genre=genre,
        limit=limit,
    )
    