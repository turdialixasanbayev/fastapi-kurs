from fastapi import FastAPI

from pydantic import BaseModel, Field, Tag, Discriminator

from typing import Union, Literal, Annotated


app = FastAPI()

# Nested models


class Adress(BaseModel):
    kocha: str
    shaxar: str
    pochta_index: str


class CreateUser(BaseModel):
    ism: str
    email: str
    tolov_manzili: Adress
    yetkazish_manzili: Adress | None = None
    # list() yoki Field(default_factory=list)
    qoshimcha_manzil: list[Adress] = []


@app.post("/users")
async def create_user(user: CreateUser) -> dict:
    data: dict[str, str] = {
        "xabar": f'{user.ism} yaratildi.',
        "tolov_shahri": user.tolov_manzili.shaxar,
    }

    return data


# Unionlar

class MatnliXabar(BaseModel):
    turi: str = "matn"
    matn: str


class RasmliXabar(BaseModel):
    turi: str = "rasm"
    rasm_url: str
    izoh: str | None = None


Xabar = Union[MatnliXabar, RasmliXabar]


@app.post("/send-message")
async def send_message(message: Xabar):
    if isinstance(message, MatnliXabar):
        return {
            'tanlangan_model': "MatnliXabar",
            "data": message,
        }
    return {
        'tanlangan_model': "RasmliXabar",
        "data": message,
    }

# Discriminated Unionlar


class Mushuk(BaseModel):
    hayvon_turi: Literal["mushuk"]
    miyovlash_balandligi: int


class It(BaseModel):
    hayvon_turi: Literal["it"]
    vovullash_kuchi: int


UyHayvoni = Annotated[Union[Mushuk, It], Field(discriminator="hayvon_turi")]


class HayvonliFoydalanuvchi(BaseModel):
    ism: str
    uy_hayvoni: UyHayvoni


@app.post("/add-uy-hayvoni")
async def add_uy_hayvoni(data: HayvonliFoydalanuvchi):
    return {
        "tanlangan_model": type(data.uy_hayvoni).__name__,
        "data": data,
    }


# Discriminator + Tag

class KartaTolov(BaseModel):
    karta_raqami: str


class NaqdTolov(BaseModel):
    summa: int


def tolov_turini_aniqla(qiymat):
    if isinstance(qiymat, dict):
        if "karta_raqami" in qiymat:
            return "karta"
        if "summa" in qiymat:
            return "naqd"
        return None
    if isinstance(qiymat, KartaTolov):
        return "karta"
    if isinstance(qiymat, NaqdTolov):
        return "naqd"
    return None


Tolov = Annotated[
    Union[
        Annotated[KartaTolov, Tag('karta')],
        Annotated[NaqdTolov, Tag('naqd')]
    ],
    Discriminator(tolov_turini_aniqla)
]


class Buyurtma(BaseModel):
    mahsulot: str
    tolov: Tolov


@app.post("/buyurtmalar")
async def buyurtma_berish(buyurtma: Buyurtma):
    return {
        "tanlangan_model": type(buyurtma.tolov).__name__,
        "data": buyurtma
    }
