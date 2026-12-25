from pydantic import BaseModel, Field, EmailStr


class Account(BaseModel):
    id: int = Field(...)
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr = Field(...)
    password: str = Field(..., min_length=8)
