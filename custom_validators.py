import re
from datetime import date

from fastapi import FastAPI, status

from pydantic import BaseModel, field_validator, model_validator, EmailStr, Field
from typing import Annotated


app = FastAPI()

# @field_validator va @model_validator


class UserCreate(BaseModel):
    username: str
    password: str
    email: EmailStr

    # default after # pydantic dan keyin/oldin
    @field_validator("username", mode="before")
    @classmethod
    def normalize_username(cls, v: str) -> str:
        return v.strip().lower() if isinstance(v, str) else v  # v - value

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Parol 8 ta belgidan uzun bo'lishi kerak.")
        if not re.search(r"[A-Z]", v):
            raise ValueError("Parolda kamida 1 ta katta harf bo'lishi kerak.")
        if not re.search(r"\d", v):
            raise ValueError("Parolda kamida 1 ta raqam bo'lishi kerak.")

        return v


class EventCreate(BaseModel):
    start_date: date
    end_date: date

    @model_validator(mode="after")
    def check_dates(self) -> "EventCreate":
        if self.end_date < self.start_date:
            raise ValueError("error message.")
        return self


class Product(BaseModel):
    name: str = Field(alias="product_name")
    internal_code: str = Field(exclude=True)
    tags: list[str] = Field(default_factory=list)
    category: str = Field(
        serialization_alias='type',
        json_schema_extra={"example": "electronics"},
    )
    price: float = Field(
        gt=0,
        description="Musbat son bo'lishi kerak.",
        examples=[19.9],
    )


PositivePrice = Annotated[
    float,
    Field(
        gt=0,
        description="Narx 0 dan katta bo'lishi kerak.",
    )
]


class Home(BaseModel):
    price: PositivePrice


product = Product(
    product_name="Laptop",
    internal_code="X99",
    tags=[
        "tag",
        'tag2,'
    ],
    category="electronics",
    price=99.99,
)

print(product.model_dump(by_alias=True))


# Amaliy qism


class ResponseScheme(BaseModel):
    message: str
    product: Product


@app.post("/products", status_code=status.HTTP_201_CREATED, response_model=ResponseScheme)
async def create_product(product: Product) -> ResponseScheme:
    # data = {
    #     "message": "Product Created.",
    #     "product": product.model_dump(by_alias=True),
    # }

    # return data

    return ResponseScheme(
        message="Product Created.",
        product=product,
    )
