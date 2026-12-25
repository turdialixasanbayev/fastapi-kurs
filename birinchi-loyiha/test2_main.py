from fastapi import FastAPI, status, HTTPException

from pydantic import BaseModel, Field


app = FastAPI(
    title="My FastAPI Project",
    description="Some description",
    version="1.0.0"
)


class ItemCreate(BaseModel):
    name: str
    price: float
    description: str


class ItemResponse(BaseModel):
    id: int = Field(..., gt=0)
    name: str
    price: float
    description: str


# Fake DB

items = {
    1: {
        "id": 1,
        "name": "Telefon",
        "price": 1500.0,
        "description": "Samsung Galaxy"
    },
    2: {
        "id": 2,
        "name": "Kompyuter",
        "price": 5000.0,
        "description": "MacBook Pro"
    },
    3: {
        "id": 3,
        "name": "Planshet",
        "price": 800.0,
        "description": "iPad Pro"
    }
}


@app.post("/items", status_code=status.HTTP_201_CREATED)
async def item_create(item: ItemCreate) -> dict:
    return {
        "success": True,
        "message": "Item created successfully!",
        "data": ItemResponse(id=1, **item.model_dump()).model_dump()
    }


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK)
async def get_item(item_id: int) -> dict:
    item = items.get(item_id)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    return {
        "success": True,
        "message": "Item retrieved successfully!",
        "data": ItemResponse(**item).model_dump()
    }
