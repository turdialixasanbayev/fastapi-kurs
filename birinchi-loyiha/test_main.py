# from fastapi import FastAPI

# from schemas.items import Item
# from schemas.create_user import CreateUser, ResponseUser

# from pydantic import BaseModel, Field, ConfigDict, EmailStr, HttpUrl


# app = FastAPI(
#     title="FastAPI Course",
#     description="This is a FastAPI course project",
#     version="1.0.0",
#     license_info={
#         "name": "MIT License",
#         "url": "https://opensource.org/licenses/MIT",
#     },
#     contact={
#         "name": "Turdiali",
#         "url": "https://www.xasanbayev.uz",
#         "email": "xasanbayev@gmail.com"
#     }
# )

# app = FastAPI()


# @app.get("/")
# async def read_root() -> dict:
# return {"Hello": "World"}


# @app.get("/items/{item_id}")
# async def read_item(item_id: int, q: str | None = None) -> dict:
#     return {"item_id": item_id, "q": q}


# @app.put("/items/{item_id}")
# async def update_item(item_id: int, item: Item) -> dict:
#     return {"item_name": item.name, "item_id": item_id}


# @app.post("/users", response_model=ResponseUser, status_code=201)
# async def create_user(user: CreateUser) -> ResponseUser:
#     return ResponseUser(id=1, email=user.email, password=user.password)


# Path, Query, Request Body Params

# Path Parameters

# @app.get("/users/{user_id}")
# async def get_user(user_id: int)-> dict:
#     return {
#         "user_id": user_id,
#         "name": "Foydalanuvchi",
#     }

# URL = Uniform Resource Locator

# Query Parameters

# @app.get("/users/")
# async def get_user_by_email(email: str)-> dict:
#     return {
#         "email": email,
#         "name": "Foydalanuvchi",
#     }

# @app.get("/products")
# async def list_products(category: str | None = None, price: float | None = None) -> dict:
#     return {
#         "category": category,
#         "price": price,
#     }


# Pagination

# @app.get("/items")
# async def get_items(skip: int = 0, limit: int = 0) -> dict:
#     return {
#         "skip": skip,
#         "limit": limit,
#         "message": f"{skip+1}-elementdan boshlanib, {limit-1}-elementgacha bo'lgan elementlar ro'yxati",
#     }

# Request Body Parameters

# class ItemCreate(BaseModel):
#     name: str = Field(..., min_length=1, max_length=100)
#     price: float = Field(..., gt=0)
#     description: str | None = None


# class ItemResponse(BaseModel):
#     name: str
#     price: float
#     description: str | None = None


# class ItemCreateResponse(BaseModel):
#     success: bool
#     message: str
#     item: ItemResponse


# @app.post("/items", status_code=201, response_model=ItemCreateResponse)
# async def create_item(item: ItemCreate) -> ItemCreateResponse:
#     item_data = ItemResponse(
#         name=item.name,
#         price=item.price,
#         description=item.description
#     )

#     return ItemCreateResponse(
#         success=True,
#         message="Item created successfully",
#         item=item_data
#     )


# Path, Query, Request Body Params


# from fastapi import FastAPI, Query, Path, Body, status, HTTPException

# from pydantic import BaseModel, Field, ConfigDict


# app = FastAPI(
#     title="FastAPI Course",
#     description="This is a FastAPI course project",
#     version="1.0.0",
#     license_info={
#         "name": "MIT License",
#         "url": "https://opensource.org/licenses/MIT"
#     },
#     contact={
#         "name": "Turdiali",
#         "url": "https://www.xasanbayev.uz",
#         "email": "turdialixasanbayev662@gmail.com"
#     }
# )


# class ItemFullUpdate(BaseModel):
#     model_config = ConfigDict(
#         title="Item Full Update",
#         description="This model is used for updating an item"
#     )

#     name: str = Field(..., min_length=1, max_length=100)
#     price: float = Field(..., gt=0)
#     description: str = Field(..., min_length=1, max_length=500)


# class ResponseStatus(BaseModel):
#     success: bool
#     status_code: int
#     message: str


# class ItemFullUpdateResponse(BaseModel):
#     status: ResponseStatus
#     data: dict


# @app.put("/users/{user_id}/items", status_code=200, response_model=ItemFullUpdateResponse)
# def update_user_item(
#     user_id: int = Path(..., gt=0),  # path param
#     notify: bool = Query(default=False),  # query param
#     item: ItemFullUpdate = Body(...)  # request body param
# ) -> ItemFullUpdateResponse:

#     return ItemFullUpdateResponse(
#         status=ResponseStatus(
#             success=True,
#             status_code=200,
#             message="User item updated successfully"
#         ),
#         data={
#             "user_id": user_id,
#             "item": item,
#             "notify": notify
#         }
#     )
