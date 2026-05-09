from pydantic import BaseModel, EmailStr, Field


class SignupRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=100)
    username: str | None = None


class SignupResponse(BaseModel):
    id: int
    email: EmailStr