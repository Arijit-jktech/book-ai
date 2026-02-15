from sqlalchemy import (
    Column,
    Integer,
    Text,
    ForeignKey,
    CheckConstraint,
    DateTime,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.session import Base


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)
    book_id = Column(
        Integer,
        ForeignKey("books.id", ondelete="CASCADE"),
        nullable=False,
    )
    user_id = Column(Integer, nullable=False)
    review_text = Column(Text)
    rating = Column(
        Integer,
        CheckConstraint("rating BETWEEN 1 AND 5"),
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    book = relationship("Book", back_populates="reviews")
