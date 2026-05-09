from sqlalchemy import select, delete
from sqlalchemy.orm import joinedload
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.entities.movie_entity import MovieEntity
from src.repositories.movie.movie_repository import MovieRepository


class MoviePostgresAdapter(MovieRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    # ---------------- CREATE ----------------
    async def create(self, movie: MovieEntity) -> MovieEntity:
        self.session.add(movie)
        await self.session.commit()
        await self.session.refresh(movie)
        return movie

    # ---------------- GET BY USER ----------------
    async def get_by_user(self, user_id: int) -> List[MovieEntity]:
        query = (
            select(MovieEntity)
            .options(joinedload(MovieEntity.user))  # eager-load user to avoid N+1
            .where(MovieEntity.user_id == user_id)
        )
        result = await self.session.execute(query)
        return result.scalars().all()

    # ---------------- GET BY ID ----------------
    async def get_by_id(self, movie_id: int) -> Optional[MovieEntity]:
        query = (
            select(MovieEntity)
            .options(joinedload(MovieEntity.user))  # eager-load user to avoid N+1
            .where(MovieEntity.id == movie_id)
        )
        result = await self.session.execute(query)
        return result.scalars().first()

    async def get_by_title_and_user(self, user_id: int, title: str):
        result = await self.session.execute(
            select(MovieEntity).where(
                MovieEntity.user_id == user_id,
                MovieEntity.title == title
            )
        )
        return result.scalar_one_or_none()
    
    # ---------------- UPDATE ----------------
    async def update(self, movie: MovieEntity) -> MovieEntity:
        self.session.add(movie)
        await self.session.commit()
        await self.session.refresh(movie)
        return movie

    # ---------------- DELETE ----------------
    async def delete(self, movie_id: int):
        await self.session.execute(delete(MovieEntity).where(MovieEntity.id == movie_id))
        await self.session.commit()

    # ---------------- FILTER ----------------
    async def get_filtered(
        self,
        user_id: int,
        title: str,
        status: Optional[str] = None,
        genre: Optional[str] = None,
        rate: Optional[str]= None
    ) -> List[MovieEntity]:
        query = select(MovieEntity).options(joinedload(MovieEntity.user))
        query = query.where(MovieEntity.user_id == user_id)

        if title:
            query = query.where(MovieEntity.title == title)
        if status:
            query = query.where(MovieEntity.status == status)
        if genre:
            query = query.where(MovieEntity.genre == genre)
        if rate:
            query = query.where(MovieEntity.rating == rate)

        result = await self.session.execute(query)
        return result.scalars().all()