from pydantic import BaseModel
from typing import Optional

class CreateMovieDTO(BaseModel):
    title: str
    genre: Optional[str]