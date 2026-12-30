from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1 import auth_router
from app.core.redis import redis


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis.ping()
    yield
    await redis.aclose()
app = FastAPI(lifespan=lifespan)
app.include_router(router=auth_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
