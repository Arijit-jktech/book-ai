from fastapi import APIRouter, Depends
from app.schemas.summary import (
    GenerateSummaryRequest,
    GenerateSummaryResponse,
)
from app.services.summary_service import generate_book_metadata
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="",
    tags=["AI"],
)


@router.post(
    "/generate-summary",
    response_model=GenerateSummaryResponse,
)
async def generate_summary(
    payload: GenerateSummaryRequest,
    current_user: User = Depends(get_current_user),
):
    return await generate_book_metadata(
        title=payload.title,
        author=payload.author,
    )
