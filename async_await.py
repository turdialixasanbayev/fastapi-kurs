import asyncio, time

# async/await mavzusi


# sync

# def get_from_db() -> dict:
#     time.sleep(2)

#     result = {
#         "object": 1,
#         "summ": 100,
#     }

#     return result

# def main() -> None:
#     print(get_from_db())
#     print(get_from_db())

# main()

# async / await

# async def get_from_db() -> dict:
#     await asyncio.sleep(1)
#     result = {"data": "Bu Data!"}
#     return result

# async def main() -> None:
#     print(await get_from_db())
#     print(await get_from_db())
#     print(await get_from_db())

# asyncio.run(main())

# sync


# def task(name: str) -> None:
#     print(f"{name} boshlandi")
#     time.sleep(2)
#     print(f"{name} tugadi")


# start = time.time()

# task("Task 1")
# task("Task 2")
# task("Task 3")

# end = time.time()

# print(f"Vaqt: {end - start:.2f}s")

# async


# async def task(name: str) -> None:
#     print(f"{name} boshlandi")
#     await asyncio.sleep(2)
#     print(f"{name} tugadi")


# async def main():
#     await asyncio.gather(
#         task("Task 1"),
#         task("Task 2"),
#         task("Task 3")
#     )


# start = time.time()

# asyncio.run(main())

# print(f"Vaqt: {time.time() - start:.2f}s")


async def get_user(user_id: int) -> dict:
    print(f"DB: User {user_id} qidirilmoqda...")

    await asyncio.sleep(2)

    user = {
        "id": user_id,
        "username": f"user_{user_id}",
        "email": f"user_{user_id}@gmail.com"
    }

    print(f"DB: User {user_id} topildi!")

    return user


async def main() -> None:
    user = await get_user(1)

    print(user)


asyncio.run(main())
