import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

import asyncio
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.pool import StaticPool

from app.main import app
from app.db.session import Base, get_db
from httpx import ASGITransport


TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,
)


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop


@pytest.fixture(autouse=True)
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)



async def override_get_db():
    async with TestingSessionLocal() as session:
        yield session


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        yield client

@pytest.fixture
async def auth_headers(client):
    await client.post(
        "/auth/register",
        json={
            "email": "user@test.com",
            "password": "password",
        },
    )
    res = await client.post(
        "/auth/login",
        data={
            "username": "user@test.com",
            "password": "password",
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture(autouse=True)
def mock_llm(monkeypatch):
    async def fake_metadata(*args, **kwargs):
        return {
            "genre": "Sci-Fi",
            "year_published": 2000,
            "summary": "Mock summary",
        }

    async def fake_review_summary(*args, **kwargs):
        return "Mock review summary"

    monkeypatch.setattr(
        "app.services.summary_service.generate_book_metadata",
        fake_metadata,
    )
    monkeypatch.setattr(
        "app.services.review_summary_service.generate_review_summary",
        fake_review_summary,
    )

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"