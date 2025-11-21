from fastapi import FastAPI
from db.main import create_db
from contextlib import asynccontextmanager
from auth.routers import auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(auth_router, prefix=f"/api/auth", tags=['Authentication'])