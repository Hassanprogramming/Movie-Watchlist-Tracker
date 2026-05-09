from datetime import datetime, timedelta
from src.repositories.auth.user_repository import UserRepository
from src.models.dtos.auth.domain.v1.auth_dto import LoginResponseDTO
from src.common.security.password import verify_password, hash_password
from src.common.security.jwt import create_access_token, create_refresh_token, decode_refresh_token
from src.common.exceptions.auth_exceptions import InvalidCredentialsException, UserNotFoundException
from src.models.entities.user_entity import UserEntity


class AuthLogic:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def login(self, email: str, password: str) -> LoginResponseDTO:

        user = await self.user_repository.get_by_email(email)

        if not user:
            raise UserNotFoundException()

        if not verify_password(password, user.password):
            raise InvalidCredentialsException()

        access_token = create_access_token(
            data={
                "sub": user.email,
                "role": user.role.name if user.role else None
            }
        )

        refresh_token = create_refresh_token(
            data={
                "sub": user.email
            }
        )

        return LoginResponseDTO(
            access_token=access_token,
            refresh_token=refresh_token
        )
        
    async def signup(self, email: str, password: str, username: str | None = None):

        # 1. check duplicate user
        existing_user = await self.user_repository.get_by_email(email)
        if existing_user:
            raise ValueError("Email already registered")

        # 2. create user entity
        user = UserEntity(
            email=email,
            password=hash_password(password),
            username=username,
        )

        # 3. save
        return await self.user_repository.create_user(user)
    
    async def refresh(self, refresh_token: str) -> LoginResponseDTO:
        """
        Validate the refresh token and issue a new access (and refresh) token
        """
        try:
            payload = decode_refresh_token(refresh_token)
            email = payload.get("sub")
            if not email:
                raise InvalidCredentialsException("Invalid refresh token")

            user = await self.user_repository.get_by_email(email)
            if not user:
                raise UserNotFoundException()

            # Generate new access token
            new_access_token = create_access_token(
                data={
                    "sub": user.email,
                    "role": user.role.name if user.role else None
                }
            )

            # Optional: generate new refresh token as well
            new_refresh_token = create_refresh_token(
                data={"sub": user.email}
            )

            return LoginResponseDTO(
                access_token=new_access_token,
                refresh_token=new_refresh_token
            )

        except Exception:
            raise InvalidCredentialsException("Invalid refresh token")