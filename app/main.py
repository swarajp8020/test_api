from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import init_db
from app.routers.tasks import router as tasks_router
from app.middleware.rate_limit import RateLimitMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="Task Management API",
    description="FastAPI CRUD API with Rate Limiting",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(RateLimitMiddleware)

app.include_router(tasks_router)


@app.get("/")
async def root():
    return {"message": "Task Management API running"}