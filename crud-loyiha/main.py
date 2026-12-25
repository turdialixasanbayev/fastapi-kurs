from uuid import uuid4, UUID
from pydantic import BaseModel, Field

from fastapi import FastAPI, HTTPException, status


# CRUD - Create, Read, Update, Delete

# Create   post
# Read     get (all-list), (one-retrieve)
# Update   put/patch put - full replace, patch optional update
# Delete   delete

# UUID - Universally Unique Identifier

# app

app = FastAPI(
    title="Mahsulot API",
    description="To'liq CRUD loyiha, Mahsulot yaratish, o'qish, o'zgartirish va o'chirish",
    version="1.0.0"
)

# root


@app.get("/")
async def read_root() -> dict:
    data = {"message": "Salom, FastAPI!"}
    return data


# Pydantic Schemas

class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    description: str | None = Field(default=None, max_length=250)


class ItemCreate(ItemBase):
    pass


class ItemReplace(ItemBase):
    pass


class ItemUpdate(ItemBase):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: float | None = Field(default=None, gt=0)
    description: str | None = Field(default=None, max_length=250)


class ItemPublic(BaseModel):
    id: UUID
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    description: str | None = Field(default=None, max_length=250)

# Database (in memory)


items_db: dict[UUID, ItemPublic] = {}


# CREATE - POST

@app.post("/items", status_code=status.HTTP_201_CREATED, response_model=ItemPublic)
async def create_item(item: ItemCreate) -> ItemPublic:
    id = uuid4()

    new_item = ItemPublic(
        id=id,
        **item.model_dump()
    )

    items_db[id] = new_item

    return new_item


# Read - Get - All


@app.get("/items", status_code=status.HTTP_200_OK, response_model=list[ItemPublic])
async def list_items(skip: int = 0, limit: int = 10) -> list[ItemPublic]:
    all_items = list(items_db.values())

    return all_items[skip: skip + limit]


# READ - GET - (One)


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=ItemPublic)
async def get_item(item_id: UUID) -> ItemPublic:
    item = items_db.get(item_id)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    return item


# Update - PUT (Patch logikasi bilan)


@app.put("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=ItemPublic)
async def item_update(item_id: UUID, item_update: ItemUpdate) -> ItemPublic:
    item = items_db.get(item_id, None)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    update_data = item_update.model_dump(exclude_unset=True)

    new_item = item.model_copy(update=update_data)

    items_db[item_id] = new_item

    return new_item


# Delete


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: UUID) -> None:
    # item = items_db.get(item_id, None)

    # if item is None:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND,
    #         detail="Mahsulot topilmadi"
    #     )

    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    del items_db[item_id]

    return None

"""
@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: UUID) -> None:

    deleted_item = items_db.pop(item_id, None)

    if deleted_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    return None
"""

# """
# Asl PUT


@app.put("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=ItemPublic)
async def replace_item(item_id: UUID, item_data: ItemReplace) -> ItemPublic:

    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    updated_item = ItemPublic(
        id=item_id,
        **item_data.model_dump()
    )

    items_db[item_id] = updated_item

    return updated_item


@app.patch("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=ItemPublic)
async def partial_update_item(item_id: UUID, item_data: ItemUpdate) -> ItemPublic:

    item = items_db.get(item_id)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mahsulot topilmadi"
        )

    update_data = item_data.model_dump(exclude_unset=True)

    updated_item = item.model_copy(update=update_data)

    items_db[item_id] = updated_item

    return updated_item

# """
