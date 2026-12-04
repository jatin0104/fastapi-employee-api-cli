from contextlib import asynccontextmanager

from fastapi import FastAPI

from config.database_conn import Base, engine
from models import User  # noqa: F401 - ensures the User table is registered on Base.metadata
from routes.user_routes import router as user_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup if they do not exist yet."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="User Management API", lifespan=lifespan)
app.include_router(user_router)
