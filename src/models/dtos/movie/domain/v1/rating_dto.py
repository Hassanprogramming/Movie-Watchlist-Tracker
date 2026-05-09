from pydantic import BaseModel, Field


class RatingDTO(BaseModel):
    # rating: int = Field(ge=1, le=100) ## handled this exception
    rating: int 
