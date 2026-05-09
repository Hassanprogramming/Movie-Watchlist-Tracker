from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime
from src.models.types.movie_status_type import MovieStatusType

class MovieResponseDTO(BaseModel):
    id: int
    user_id: int
    title: str
    genre: Optional[str]
    status: MovieStatusType
    rating: Optional[float]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True
        from_attributes = True
