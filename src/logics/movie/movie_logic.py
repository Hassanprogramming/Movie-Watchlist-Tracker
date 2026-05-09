from typing import List
from src.models.entities.movie_entity import MovieEntity
from src.models.types.movie_status_type import MovieStatusType
from src.repositories.movie.movie_repository import MovieRepository
from src.mappers.movie_mapper import MovieMapper
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from src.common.exceptions.movie_exceptios import MovieNotFoundException, RatingMovieException, MovieAlreadyExistException


class MovieLogic:

    def __init__(self, movie_repository: MovieRepository):
        self.movie_repository = movie_repository

    # ---------------- CREATE MOVIE ----------------
    async def create_movie(self, user_id: int, dto):
        existing_movie = await self.movie_repository.get_by_title_and_user(user_id, dto.title)
        if existing_movie:
            raise MovieAlreadyExistException()

        movie = MovieEntity(
            user_id=user_id,
            title=dto.title,
            genre=dto.genre,
            status=MovieStatusType.PLANNED,
        )
        
        movie = await self.movie_repository.create(movie)
        return MovieMapper.to_dto(movie)

    # ---------------- LIST MOVIES ----------------
    async def get_movies(self, user_id, title=None, status=None, genre=None, rate=None) -> List:
        movies = await self.movie_repository.get_filtered(user_id, title, status, genre, rate)
        return MovieMapper.to_dto_list(movies)

    # ---------------- GET SINGLE MOVIE ----------------
    async def get_movie(self, user_id, movie_id):
        movie = await self.movie_repository.get_by_id(movie_id)
        if not movie or movie.user_id != user_id:
            raise MovieNotFoundException()
        return MovieMapper.to_dto(movie)

    # ---------------- UPDATE MOVIE ----------------
    async def update_movie(self, user_id, movie_id, dto):
        movie = await self.movie_repository.get_by_id(movie_id)
        if not movie or movie.user_id != user_id:
            raise MovieNotFoundException()
        movie.title = dto.title
        movie.genre = dto.genre
        movie = await self.movie_repository.update(movie)
        return MovieMapper.to_dto(movie)

    # ---------------- UPDATE STATUS ----------------
    async def update_status(self, user_id, movie_id, status: MovieStatusType):
        movie = await self.movie_repository.get_by_id(movie_id)
        if not movie or movie.user_id != user_id:
            raise MovieNotFoundException()
        movie.status = status
        movie = await self.movie_repository.update(movie)
        return MovieMapper.to_dto(movie)

    # ---------------- RATE MOVIE ----------------

    async def rate_movie(self, user_id: int, movie_id: int, rating: int):
        if rating < 1 or rating > 10:
            raise RatingMovieException()

        valid_statuses = [MovieStatusType.WATCHED, MovieStatusType.WATCHING]
        result = await self.movie_repository.session.execute(
            select(MovieEntity)
            .where(
                MovieEntity.id == movie_id,
                MovieEntity.user_id == user_id,
                MovieEntity.status.in_(valid_statuses)
            )
            .options(
                joinedload(MovieEntity.user),
            )
            .limit(1)
        )
        movie = result.scalar_one_or_none()

        if not movie:
            raise RatingMovieException.rating_unwatched_movie()

        movie.rating = rating
        movie = await self.movie_repository.update(movie)

        return MovieMapper.to_dto(movie)

    # ---------------- DELETE MOVIE ----------------
    async def delete_movie(self, user_id, movie_id):
        movie = await self.movie_repository.get_by_id(movie_id)
        if not movie or movie.user_id != user_id:
            raise MovieNotFoundException()
        await self.movie_repository.delete(movie.id)

    # ---------------- STATS ----------------
    async def get_stats(self, user_id):
        movies = await self.movie_repository.get_by_user(user_id)
        total = len(movies)
        watched = len([m for m in movies if m.status == MovieStatusType.WATCHED])
        watching = len([m for m in movies if m.status == MovieStatusType.WATCHING])
        planned = len([m for m in movies if m.status == MovieStatusType.PLANNED])
        rated_movies = [m for m in movies if getattr(m, "rating", None)]
        avg_rating = sum(m.rating for m in rated_movies) / len(rated_movies) if rated_movies else 0
        return {
            "total": total,
            "watched": watched,
            "watching": watching,
            "planned": planned,
            "average_rating": round(avg_rating, 2)
        }
