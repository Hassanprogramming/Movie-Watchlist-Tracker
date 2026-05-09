from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.dtos.auth.domain.v1.sign_up_dto import SignupRequest, SignupResponse
from src.logics.auth.auth_logic import AuthLogic
from src.common.database.database import get_db_session
from src.configs.containers import container

router = APIRouter()


async def get_auth_logic(
    db: AsyncSession = Depends(get_db_session),
):
    return container.get_auth_logic(db)


@router.post("/register", response_model=SignupResponse)
async def register(
    payload: SignupRequest,
    auth_logic: AuthLogic = Depends(get_auth_logic),
):
    try:
        user = await auth_logic.signup(
            email=payload.email,
            password=payload.password,
            username=payload.username,
        )

        return SignupResponse(
            id=user.id,
            email=user.email,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )