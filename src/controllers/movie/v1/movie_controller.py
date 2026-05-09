from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from src.common.security.dependencies import get_current_user
from src.models.dtos.movie.domain.v1.create_movie_dto import CreateMovieDTO
from src.models.dtos.movie.domain.v1.update_movie_dto import UpdateMovieDTO
from src.models.dtos.movie.domain.v1.rating_dto import RatingDTO
from src.models.dtos.movie.domain.v1.status_dto import StatusDTO
from src.models.dtos.movie.domain.v1.movie_filter_dto import MovieFilterDTO
from src.models.dtos.movie.domain.v1.movie_response_dto import MovieResponseDTO
from src.models.dtos.movie.repository.movie_stats_dto import MovieStatsDTO
from src.common.database.database import get_db_session
from src.configs.containers import container

router = APIRouter()

async def get_movie_logic(
    db: AsyncSession = Depends(get_db_session),
):
    return container.get_movie_logic(db)

# ---------------- CREATE ----------------
@router.post("/", response_model=MovieResponseDTO)
async def create_movie(dto: CreateMovieDTO, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.create_movie(user.id, dto)

# ---------------- GET STATS ----------------
@router.get("/stats", response_model=MovieStatsDTO)
async def movie_stats(
    user=Depends(get_current_user),
    movie_logic=Depends(get_movie_logic),
):
    return await movie_logic.get_stats(user.id)

# ---------------- LIST ----------------
@router.get("/", response_model=List[MovieResponseDTO])
async def get_movies(filter: MovieFilterDTO = Depends(), user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.get_movies(user.id, filter.title, filter.status, filter.genre, filter.rate)

# ---------------- GET SINGLE ----------------
@router.get("/{movie_id}", response_model=MovieResponseDTO)
async def get_movie(movie_id: int, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.get_movie(user.id, movie_id)

# ---------------- UPDATE ----------------
@router.put("/{movie_id}", response_model=MovieResponseDTO)
async def update_movie(movie_id: int, dto: UpdateMovieDTO, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.update_movie(user.id, movie_id, dto)

# ---------------- UPDATE STATUS ----------------
@router.patch("/{movie_id}/status", response_model=MovieResponseDTO)
async def update_status(movie_id: int, dto: StatusDTO, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.update_status(user.id, movie_id, dto.status)

# ---------------- RATE ----------------
@router.patch("/{movie_id}/rating", response_model=MovieResponseDTO)
async def rate_movie(movie_id: int, dto: RatingDTO, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    return await movie_logic.rate_movie(user.id, movie_id, dto.rating)

# ---------------- DELETE ----------------
@router.delete("/{movie_id}", response_model=dict)
async def delete_movie(movie_id: int, user=Depends(get_current_user), movie_logic=Depends(get_movie_logic)):
    await movie_logic.delete_movie(user.id, movie_id)
    return {"message": "Movie deleted successfully"}