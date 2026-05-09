from abc import ABC, abstractmethod
from sqlalchemy import select
from src.models.entities.user_entity import UserEntity
from src.models.entities.role_entity import RoleEntity


class UserRepository(ABC):

    @abstractmethod
    async def get_by_email(self, email: str) -> UserEntity | None:
        pass

    @abstractmethod
    async def create_user(self, email: str, password: str) -> UserEntity:
        pass
