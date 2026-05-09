from pydantic import BaseModel
from typing import Optional

class UpdateMovieDTO(BaseModel):
    title: Optional[str]
    genre: Optional[str]