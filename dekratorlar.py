# Python Decorators

from functools import wraps
from threading import Thread



# def salom():
#     print("Salom, Turdiali!")

# salom()

# def my_decorator(func):
#     def wrapper():
#         print("Funksiya boshlanmoqda...")
#         func()
#         print("Funksiya tugadi!")

#     return wrapper


# def salom():
#     print("Salom, Turdiali!")


# salom = my_decorator(salom)

# salom()

# def my_decorator(func):
#     def wrapper():
#         print("Funksiya boshlanmoqda...")
#         func()
#         print("Funksiya tugadi!")

#     return wrapper


# @my_decorator
# def salom():
#     print("Salom, Turdiali!")


# salom()


# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Funksiya ishga tushdi")

#         result = func(*args, **kwargs)

#         print("Funksiya yakunlandi")

#         return result

#     return wrapper


# @decorator
# def hisobla(a, b):
#     return a + b


# print(hisobla(10, 20))

# def birinchi(func):
#     def wrapper():
#         print("Birinchi decorator")
#         func()
#     return wrapper


# def ikkinchi(func):
#     def wrapper():
#         print("Ikkinchi decorator")
#         func()
#     return wrapper


# @birinchi
# @ikkinchi
# def salom():
#     print("Salom!")


# salom()


# def decorator(func): # dekorator ochildi
#     @wraps(func) # funksiya o'zligini saqlab qoladi
#     def wrapper(*args, **kwargs): # wrapper - barcha qo'shimcha ishlar shu yerda
#         print("Funksiya boshlandi...")

#         result = func(*args, **kwargs)

#         print("Funksiya tugadi!")

#         return result

#     return wrapper # dekorator wrapper ni qaytaradi


# @decorator
# def salom():
#     """Salomlashish funksiyasi."""
#     print("Salom!")


# salom()

# print("....Funksiya nomi va docs haqida data....")

# print(salom.__name__)
# print(salom.__doc__)


# #### Hisob kitob decorator

# def calculate_dec(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Funksiya boshlandi...")
#         result = func(*args, **kwargs)
#         print("Funksiya tugadi!")
#         return result

#     return wrapper

# @calculate_dec
# def hisobla(a: int, b: int) -> int:
#     """
#     Ikki sonni qo'shadi.

#     Args:
#         a (int): Birinchi son.
#         b (int): Ikkinchi son.

#     Returns:
#         int: Ikki sonning yig'indisi.
#     """

#     return a + b

# print(hisobla(a=4, b=6))

# print("Funksiya meta data: ")

# print(hisobla.__name__)
# print(hisobla.__doc__)


### run_in_background 


def run_in_background(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        thread = Thread(
            target=func,
            args=args,
            kwargs=kwargs
        )

        thread.start()

        return thread

    return wrapper


@run_in_background
def func(*args, **kwargs):
    pass

