## Context manager

from contextlib import contextmanager, asynccontextmanager

# from fastapi import FastAPI

"""
@asynccontextmanager
async def lifespan(app: FastAPI):
    # start server

    # await db.connect()

    print("server tayyor db ga ulanildi!")

    # yield

    # shotdown

    # await db.disconnect()

    print("server toxtatildi, Db uzildi!")
    """

# app = FastAPI(lifespan=lifespan)


# @app.get("/")
# async def get_home_page()-> str:
#     return "Salom"

# with

file_path = "/home/turdiali/Projects/fastapi_kurs/dataclass.py"

with open(file_path) as fayl:
    mazmun = fayl.read()
    print(mazmun)

# Context manager decorator


class SessionLocal:
    def __init__(self):
        self.objects = []
        print("Session yaratildi!")

    def add(self, obj):
        self.objects.append(obj)
        print(f"Object session'ga qo'shildi: {obj}")

    def commit(self):
        print(f"Database'ga saqlandi: {self.objects}")

    def rollback(self):
        self.objects.clear()
        print("O'zgarishlar bekor qilindi!")

    def close(self):
        print("Session yopildi!")


@contextmanager
def db_session():
    session = SessionLocal()

    try:
        yield session
        session.commit()

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()


new_user = "Turdiali"

with db_session() as db:
    db.add(new_user)
