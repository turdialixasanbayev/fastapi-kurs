from dataclasses import dataclass, field
from fastapi import FastAPI


app = FastAPI()


# @app.get("/")
# async def main() -> dict:
#     return {"salom": "salom dunyo"}

@dataclass
class Mahsulot:
    id: int
    nomi: str
    narx: float


@app.get("/mahsulot/{id}")
async def get_mahsulot(id: int) -> Mahsulot:
    return Mahsulot(
        id=id,
        nomi="Olma",
        narx=4_000.00
    )
