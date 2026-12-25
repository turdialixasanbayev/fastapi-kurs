from fastapi import FastAPI, Request, Depends

from custom_lifespan import lifespan

from simulator_functions import get_db


app = FastAPI(lifespan=lifespan) # yangi usul


"""

Eski usul

@app.on_event("startup")
async def startup():
    print("Application started!")

@app.on_event("shutdown")
async def shutdown():
    print("Application stopped!")

"""


@app.get("/")
async def read_root() -> dict:
    data = {"message": "Salom"}
    return data

# @app.get("/db") # request orqali olish
# async def connect_to_db(request: Request):
#     return app.state.db

@app.get("/db")
async def connect_to_db(db = Depends(get_db)):
    return str(db)
