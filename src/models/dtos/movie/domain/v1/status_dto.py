from pydantic import BaseModel
from src.models.types.movie_status_type import MovieStatusType

class StatusDTO(BaseModel):
    status: MovieStatusType