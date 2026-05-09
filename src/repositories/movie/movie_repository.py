from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from src.models.entities.movie_entity import MovieEntity
from src.models.types.movie_status_type import MovieStatusType

class MovieRepository(ABC):

    @abstractmethod
    async def create(self, movie: MovieEntity) -> MovieEntity:
        pass

    @abstractmethod
    async def get_by_user(self, user_id: int) -> List[MovieEntity]:
        pass

    @abstractmethod
    async def get_by_id(self, movie_uuid: int) -> Optional[MovieEntity]:
        pass

    @abstractmethod
    async def get_by_title_and_user(self, user_id: int, title: str) -> List[MovieEntity]:
        pass
    
    @abstractmethod
    async def update(self, movie: MovieEntity) -> MovieEntity:
        pass

    @abstractmethod
    async def delete(self, movie_uuid: int):
        pass

    @abstractmethod
    async def get_filtered(
        self,
        user_id: UUID,
        title: str,
        status: Optional[MovieStatusType] = None,
        genre: Optional[str] = None,
        rate: Optional[str] = None
    ) -> List[MovieEntity]:
        pass