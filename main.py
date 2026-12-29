from fastapi import FastAPI

from app.api.v1 import auth_router

app = FastAPI()
app.include_router(router=auth_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
