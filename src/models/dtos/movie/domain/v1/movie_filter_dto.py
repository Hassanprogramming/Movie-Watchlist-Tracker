from pydantic import BaseModel
from typing import Optional
from src.models.types.movie_status_type import MovieStatusType

class MovieFilterDTO(BaseModel):
    title: Optional[str] = None
    status: Optional[MovieStatusType] = None
    genre: Optional[str] = None
    rate: Optional[float] = None