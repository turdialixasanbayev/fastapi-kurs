### Dynamic Hints

# ism = "Ali" # dinamik str
# yosh = 25 # dinamik int
# narx = 100.5 # dinamik float

# print(type(ism)) # <class 'str'>
# print(type(yosh)) # <class 'int'>
# print(type(narx)) # <class 'float'>

# Type Hints python 3.5+ Static Hints

# ism: str = "Ali"
# yosh: int = 25
# narx: float = 100.5
# is_active: bool = True

# print(type(ism)) # <class 'str'>
# print(type(yosh)) # <class 'int'>
# print(type(narx)) # <class 'float'>
# print(type(is_active)) # <class 'bool'>

# def salom_ber(ism: str) -> str:
#     return f"Salom {ism}!"

# print(salom_ber("Ali")) # Salom Ali!

# fast api

# @app.get("/user/{user_id}")
# def get_user(user_id: int) -> dict:
#     return {
#         "user_id": user_id,
#     }

# /user/123 -> user_id = 123

# /user/abs -> user_id = "abs" (xato)

### python 3.9+

# from typing import List, Dict, Tuple, Set

# list

# ismlar: list[str] = ["Ali", "Vali", "Hasan", "Husan"]

# sonlar: list[int] = [1, 2, 3, 4, 5]

# for ism in ismlar:
#     print(ism)

# for son in sonlar:
#     print(son)

# dict

# baholar: dict[str, int] = {
#     "Ali": 5,
#     "Vali": 4,
#     "Hasan": 3,
#     "Husan": 2,
# }

# for ism, baho in baholar.items():
#     print(f"{ism}ning bahosi: {baho}")

# tuple

# oylar: tuple[str, ...] = (
#     "Yanvar",
#     "Fevral",
#     "Mart",
#     "Aprel",
#     "May",
#     "Iyun",
#     "Iyul",
#     "Avgust",
#     "Sentyabr",
#     "Oktyabr",
#     "Noyabr",
#     "Dekabr",
# )

# for oy in oylar:
#     print(oy)

# set

# my_tech: set[str] = {"Python", "FastAPI", "Django", "DRF"}

# for tech in my_tech:
#     print(tech)

# funksiya

# def avg(sonlar: list[float]) -> float:
#     return sum(sonlar) / len(sonlar)

# print(avg([1, 2, 3, 4, 5])) # 3.0

# def avg(sonlar: list[float]) -> float:
#     print(sum(sonlar) / len(sonlar))

# avg([1, 2, 3, 4, 5]) # 3.0
