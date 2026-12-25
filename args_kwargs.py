# *args, **kwargs

# *args

# def summ(*args: int) -> int:
#     print(type(args))
#     print(args)
#     return sum(args)

# print(summ())

# **kwargs

# def get_profile(**kwargs: str) -> None:
#     ism = kwargs.get("ism", None)
#     print(ism)

#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# get_profile(ism="Ali", shahar="Toshkent")

# def fayl_saqlash(fayl_nomi: str, *, qayta_yozish: bool = False, zip: bool = False, **kwargs) -> None:
#     print(fayl_nomi)
#     print(qayta_yozish)
#     print(zip)
#     bu_txt = kwargs.get("bu_txt")
#     print(bu_txt)

# fayl_saqlash("malumot.txt", bu_txt=True, zip=True, qayta_yozish=True)

# user.model_dump(exclude={"parol"})
