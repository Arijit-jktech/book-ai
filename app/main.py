from fastapi import FastAPI
from app.api import books, reviews, auth, users, summary, recommendations
from fastapi.exceptions import RequestValidationError
from app.core.exceptions import (
    validation_exception_handler,
    generic_exception_handler,
)
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title="Book AI")

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

app.add_exception_handler(
    Exception,
    generic_exception_handler,
)

app.include_router(auth.router)
app.include_router(books.router)
app.include_router(reviews.router)
app.include_router(users.router)
app.include_router(summary.router)
app.include_router(recommendations.router)