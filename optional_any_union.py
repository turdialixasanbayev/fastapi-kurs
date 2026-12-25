### Optional, Union, Any

### Optional[x] = Union[x, None] x yoki None

# from typing import Optional, Union, Any

from typing import Any

# def get_user_by_username(username: Optional[str] = None) -> Optional[dict]: # eski usul
#     if username is None:
#         return None
#     user_data = {"username": username, "email": f"{username}@example.com"}
#     return user_data

# print(get_user_by_username("john_doe")) # Output: {'username': 'john_doe', 'email': 'john_doe@example.com'}
# print(get_user_by_username()) # Output: None

# Optional[str] = str | None

# def get_user_by_username(username: str | None = None) -> dict | None: # yangi usul
#     if username is None:
#         return None
#     user_data = {"username": username, "email": f"{username}@example.com"}
#     return user_data

# print(get_user_by_username("turdialixasanbayev")) # Output: {'username': 'turdialixasanbayev', 'email': 'turdialixasanbayev@example.com'}
# print(get_user_by_username()) # Output: None

# fast api


# @app.get("/qidirish")
# def qidirish(q: str | None = None)-> dict:
#     # GET /qidirish -> q = None
#     # GET /qidirish?q=python -> q = "python"

#     # if q:
#     #     return {"natija": f"Qidiruv natijasi: {q}"}
#     # else:
#     #     return {"natija": "Qidiruv natijasi topilmadi"}

#     if q:
#         return {"natija": f"Qidiruv natijasi: {q}"}
#     return {"natija": "Qidiruv natijasi topilmadi"} # shu holda ham ishlaydi

### Union

# Union[x, y] -> x | y

# def topish(id: int | str) -> str: # yangi usul
#     if isinstance(id, int):
#         return f"ID raqam: {id}"
#     elif isinstance(id, str):
#         return f"ID matn: {id}"
#     else:
#         return "Noto'g'ri ID turi"

# print(topish(123)) # Output: ID raqam: 123
# print(topish("abc")) # Output: ID matn: abc
# print(topish(12.34)) # Output: Noto'g'ri ID turi

# def topish_union(id: Union[int, str]) -> str: # eski usul
#     if isinstance(id, int):
#         return f"ID raqam: {id}"
#     elif isinstance(id, str):
#         return f"ID matn: {id}"
#     else:
#         return "Noto'g'ri ID turi"


# print(topish_union(456)) # Output: ID raqam: 456
# print(topish_union("xyz")) # Output: ID matn: xyz
# print(topish_union(12.34)) # Output: Noto'g'ri ID turi


### Any

# def log(qiymat: Any = None) -> None:
#     print(f"[Log]: {qiymat}")

# log("Hello, World!")  # Output: [Log]: Hello, World!
# log(123)  # Output: [Log]: 123
# log([1, 2, 3])  # Output: [Log]: [1, 2, 3]


"""
Eski uslub (python < 3.10)                    Yangi uslub (python > 3.10)

====================================================================================

Optional[str]                                 str | None
Union[int, str]                               int | str

======================================================================================

List[str]                                     list[str]
Dict[str, int]                                dict[str, int]
Tuple[x, ...]                                 tuple[x, ...]

"""

# from typing import List, Dict, Optional, Union

# # eski usul import kerak

# def eski(ismlar: List[str], baholar: Dict[str, int], izoh: Optional[str] = None) -> Union[str, None]:
#     ...

# # yangi import shart emas

# def yangi(ismlar: list[str], baholar: dict[str, int], izoh: str | None = None) -> str | None:
#     ...

# switch/case -> match

# def status_xabar(kod: int) -> str:
#     match kod:
#         case 200:
#             return "Success!"
#         case 201:
#             return "Created!"
#         case 404:
#             return "Not Found!"
#         case _:
#             return "Default"

# print(status_xabar(201))

"""
match kod:
    case 200 | 201:
        print("Success!")
    case 400 | 404:
        print("Client Error!")
    case 500 | 502:
        print("Server Error!")
    case _:
        print("Unknown Status")
"""

# def status_xabar(kod: int) -> str:
#     match True:
#         case _ if kod == 200:
#             return "Success!"
#         case _ if kod == 201:
#             return "Created!"
#         case _ if kod == 404:
#             return "Not Found!"
#         case _:
#             return "Default"

# print(status_xabar(201))
