from pydantic import BaseModel, Field, EmailStr


class CreateUser(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)

class ResponseUser(BaseModel):
    id: int
    email: str
    password: str
