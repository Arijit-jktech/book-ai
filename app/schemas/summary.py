from pydantic import BaseModel, Field


class GenerateSummaryRequest(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)


class GenerateSummaryResponse(BaseModel):
    genre: str
    year_published: int
    summary: str
