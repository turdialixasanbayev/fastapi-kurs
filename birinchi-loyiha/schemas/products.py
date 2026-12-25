from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str = Field(..., min_length=1, max_length=128)
    price: float = Field(..., gt=0)
    description: str = Field(default="Tavsif yo'q", max_length=512)

    # ... = required field
    # default = default value ### optional field
