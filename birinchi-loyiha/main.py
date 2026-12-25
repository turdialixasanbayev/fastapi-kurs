from fastapi import FastAPI, status, Response, Header, Body, Cookie

from fastapi.responses import JSONResponse

from pydantic import BaseModel, Field, EmailStr


app = FastAPI()


# class UserCreate(BaseModel):
#     username: str = Field(min_length=3, max_length=50)
#     email: EmailStr
#     password: str = Field(min_length=8)


# class UserResponse(BaseModel):
#     id: int
#     username: str
#     email: str

# response model


# @app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
# def create_user(user: UserCreate) -> dict:
#     return {
#         "id": 1,
#         "username": user.username,
#         "email": user.email,
#         "password": user.password
#     }


# @app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
# def create_user(user: UserCreate) -> UserResponse:

#     # return UserResponse(id=1, **user.model_dump()) # // bu ikkisi aynan bir narsa

#     # UserResponse dict qabul qiladi shuning uchun user.model_dump() qilindi

#     return UserResponse(
#         id=1,
#         username=user.username,
#         email=user.email
#     )


# @app.get("/", status_code=status.HTTP_200_OK)
# async def read_root() -> dict:
#     data = {"message": "This is root!"}
#     return data

# Response, JSONResponse

# @app.get("/example")
# async def example() -> Response:
#     return Response(
#         content="Hello World",
#         media_type="text/plain",
#         status_code=status.HTTP_200_OK
#     )

# @app.get("/custom")
# async def custom_response() -> JSONResponse:
#     return JSONResponse(
#         content={"message": "Success"},
#         status_code=status.HTTP_200_OK
#     )

# list[] bilan response model


# fake_db = [
#     {
#         "id": 1,
#         "username": "turdiali",
#         "email": "turdiali@gmail.com",
#         "password": "password123"
#     },
#     {
#         "id": 2,
#         "username": "ali",
#         "email": "ali@gmail.com",
#         "password": "password1234"
#     }
# ]


# @app.get("/users", response_model=list[UserResponse], status_code=status.HTTP_200_OK)
# async def get_users() -> list[UserResponse]:
#     return fake_db


# @app.get("/users", response_model=list[UserResponse], status_code=status.HTTP_200_OK)
# async def get_users() -> list[UserResponse]:
#     pydantic_fake_db = [
#         UserResponse(
#             id=1,
#             username="turdiali",
#             email="turdiali@gmail.com"
#         ),
#         UserResponse(
#             id=2,
#             username="ali",
#             email="ali@gmail.com"
#         )
#     ]

#     return pydantic_fake_db

# Headerlar

# @app.get("/users", status_code=status.HTTP_200_OK)
# async def get_users(user_agent: str = Header()) -> dict:
#     return {"user_agent": user_agent}


# @app.get("/my-profile", status_code=status.HTTP_200_OK)
# async def get_my_pprofile(token: str = Header()) -> dict:
#     data = {
#         "message": "Welcome to profile page!",
#         "token": token
#     }
#     return data


# Response va JSONResponse orqali CustomHeader berish

# @app.get("/users", status_code=status.HTTP_200_OK)
# async def get_users(response: Response) -> dict:
#     response.headers["X-App-Name"] = "Turdiali API"
#     response.headers["X-API-Version"] = "1.0"

#     data = {"message": "Success"}

#     return data

# @app.get("/custom", status_code=status.HTTP_200_OK)
# async def custom() -> JSONResponse:
#     return JSONResponse(
#         content={"message": "Success"},
#         headers={
#             "X-App-Name": "Turdiali API",
#             "X-API-Version": "1.0"
#         }
#     )


# @app.post("/items", status_code=status.HTTP_201_CREATED)
# async def create_item(name: str = Body(embed=True), price: float = Body(gt=0)) -> dict:
#     data = {"name": name, "price": price}

#     return data


# @app.get("/profile", status_code=status.HTTP_200_OK)
# async def get_profile(
#     authorization: str = Header(),
#     accept_language: str = Header(default="uz")
# ) -> dict:

#     data = {
#         "authorization": authorization,
#         "language": accept_language
#     }

#     return data

# Cookie

# @app.get("/profile")
# def get_profile(
#     session_id: str | None = Cookie(default=None)
# ):
#     return {
#         "session_id": session_id
#     }

# @app.post("/login")
# def login(response: Response):

#     response.set_cookie(
#         key="session_id",
#         value="abc123",
#         httponly=True,
#         secure=True,
#         samesite="lax"
#     )

#     return {
#         "message": "Login successful"
#     }


"""
key	        Cookie nomi
value	    Cookie qiymati
max_age	    Yashash muddati, sekundlarda
expires	    Tugash vaqti
path	    Qaysi path uchun amal qilishi
domain	    Qaysi domain uchun amal qilishi
secure	    Faqat HTTPS
httponly	JavaScript'dan himoyalash
samesite	Cross-site cookie siyosati
"""

# @app.post("/login")
# def login():

#     response = JSONResponse(
#         content={
#             "message": "Login successful"
#         }
#     )

#     response.set_cookie(
#         key="session_id",
#         value="abc123",
#         httponly=True,
#         secure=True,
#         samesite="lax"
#     )

#     return response

# delete cookie 

# @app.post("/logout")
# def logout(response: Response):

#     response.delete_cookie(
#         key="session_id",
#         path="/"
#     )

#     return {
#         "message": "Logout successful"
#     }
