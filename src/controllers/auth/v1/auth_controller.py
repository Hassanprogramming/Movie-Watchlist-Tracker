from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from src.models.dtos.auth.domain.v1.auth_dto import LoginRequestDTO
from src.models.dtos.auth.domain.v1.user_dto import UserResponseDTO
from src.logics.auth.auth_logic import AuthLogic
from src.common.exceptions.auth_exceptions import InvalidCredentialsException
from src.common.security.dependencies import get_current_user
from src.common.database.database import get_db_session
from src.configs.containers import container


router = APIRouter()

async def get_auth_logic(
    db: AsyncSession = Depends(get_db_session),
):
    return container.get_auth_logic(db)

@router.post("/login")
async def login(
    payload: LoginRequestDTO,
    auth_logic: AuthLogic = Depends(get_auth_logic),
):
    return await auth_logic.login(
        email=payload.email,
        password=payload.password
    )


@router.post("/refresh")
async def refresh(
    refresh_token: Optional[str] = Body(None, embed=True),
    auth_logic: AuthLogic = Depends(get_auth_logic)
):
    if not refresh_token:
        raise HTTPException(status_code=400, detail="Refresh token is required")

    try:
        result = await auth_logic.refresh(refresh_token)
        return {
            "access_token": result.access_token,
            "refresh_token": result.refresh_token,
            "token_type": "bearer"
        }
    except InvalidCredentialsException:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")


@router.get("/me", response_model=UserResponseDTO)
async def me(
    user = Depends(get_current_user),
):
    """
    Get the current logged-in user info.
    `get_current_user` extracts the user from JWT.
    """
    return user