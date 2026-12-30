from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.responses import JSONResponse

from app.api.v1 import auth_router, users_router, documents_router
from app.core.redis import redis
from app.core.exceptions import DomainException


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis.ping()
    yield
    await redis.aclose()
app = FastAPI(lifespan=lifespan)
app.include_router(router=auth_router)
app.include_router(router=users_router)
app.include_router(router=documents_router)

@app.exception_handler(DomainException)
async def exception_handler(request, exc):
    return JSONResponse(
        status_code= exc.status_code,
        content={"detail": exc.message}
    )

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
