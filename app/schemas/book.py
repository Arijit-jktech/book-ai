from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from pydantic import ConfigDict

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    author: str = Field(..., min_length=1, max_length=255)


class BookCreate(BookBase):
    """
    Schema used when creating a new book.
    """
    pass


class BookUpdate(BaseModel):
    """
    Schema used when updating an existing book.
    All fields are optional to allow partial updates.
    """
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    author: Optional[str] = Field(None, min_length=1, max_length=255)


class BookResponse(BookBase):
    """
    Schema returned in API responses.
    """
    id: int
    created_at: datetime
    genre: str

    model_config = ConfigDict(from_attributes=True)
