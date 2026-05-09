from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from src.common.security.jwt import decode_access_token, decode_refresh_token
from src.repositories.auth.user_repository import UserRepository
from src.common.database.database import get_db_session
from src.configs.containers import container

security = HTTPBearer()


async def get_user_repository(
    db: AsyncSession = Depends(get_db_session),
):
    return container.get_user_repository(db)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    user_repo: UserRepository = Depends(get_user_repository),
):
    """
    Get the current logged-in user from an access token
    """
    token = credentials.credentials

    try:
        payload = decode_access_token(token)
        email = payload.get("sub")

        if not email:
            raise HTTPException(status_code=401, detail="Invalid token")

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = await user_repo.get_by_email(email)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


async def get_user_from_refresh_token(
    refresh_token: str,
    user_repo: UserRepository = Depends(get_user_repository),
):
    """
    Get user from a refresh token
    """
    try:
        payload = decode_refresh_token(refresh_token)
        email = payload.get("sub")

        if not email:
            raise HTTPException(status_code=401, detail="Invalid refresh token")

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")

    user = await user_repo.get_by_email(email)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user