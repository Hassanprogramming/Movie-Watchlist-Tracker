from pydantic import BaseModel
from typing import Optional

class UserResponseDTO(BaseModel):
    id: int
    email: str
    username: Optional[str]
    role: Optional[str]

    class Config:
        orm_mode = True