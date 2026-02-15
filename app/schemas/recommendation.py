from pydantic import BaseModel
from typing import Optional


class RecommendationResponse(BaseModel):
    id: int
    title: str
    author: str
    genre: Optional[str]
    average_rating: Optional[float]
