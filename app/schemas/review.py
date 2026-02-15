from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from pydantic import ConfigDict

class ReviewCreate(BaseModel):
    review_text: Optional[str] = Field(
        None,
        description="User review text",
    )
    rating: Optional[int] = Field(
        None,
        ge=1,
        le=5,
        description="Rating from 1 to 5",
    )


class ReviewResponse(BaseModel):
    id: int
    book_id: int
    user_id: int
    review_text: Optional[str]
    rating: Optional[int]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
