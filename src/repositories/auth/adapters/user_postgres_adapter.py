from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.entities.user_entity import UserEntity
from src.repositories.auth.user_repository import UserRepository
from src.common.security.password import hash_password


class UserPostgresAdapter(UserRepository):

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> UserEntity | None:

        result = await self.session.execute(
            select(UserEntity).where(UserEntity.email == email)
        )

        return result.scalars().first()

    async def create_user(self, user: UserEntity):
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user