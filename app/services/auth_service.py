from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories.user_repo import get_user_by_email, create_user
from app.core.security import hash_password, verify_password, create_access_token
from app.core.config import settings

async def register_user(
    db,
    email: str,
    password: str,
    admin_secret: str | None = None,
):
    existing = await get_user_by_email(db, email)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="User already exists",
        )

    role = "user"
    if admin_secret and admin_secret == settings.ADMIN_BOOTSTRAP_SECRET:
        role = "admin"

    user = User(
        email=email,
        hashed_password=hash_password(password),
        role=role,
        is_active=True,
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def authenticate_user(
    db: AsyncSession,
    email: str,
    password: str,
) -> str:
    user = await get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    token = create_access_token(
        data={"sub": str(user.id), "role": user.role}
    )
    return token

