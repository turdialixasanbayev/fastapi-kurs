from fastapi import FastAPI

from contextlib import asynccontextmanager

from simulator_functions import get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        # Startup

        print("Application started!")

        app.state.db = await get_db()

        yield

    except Exception as e:
        print(f"Error: {e}")
        raise

    finally:

        # Shutdown

        print("Application stopped!")

        if hasattr(app.state, "db"):
            print("Database disconnected!")
