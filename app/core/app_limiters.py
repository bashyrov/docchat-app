from fastapi import HTTPException
from starlette.requests import Request
from app.core.redis import redis


async def check(key: str, window: int, limit: int):
    async with redis.pipeline(transaction=True) as pipe:
        pipe.set(key, 0, ex=window, nx=True)
        pipe.incr(key)
        _, count = await pipe.execute()
    if count > limit:
        raise HTTPException(
            status_code=429,
            detail="Too many requests",
            headers={"Retry-After": str(window)}
        )

def rate_limiter(name: str, limit: int = 10, window: int = 60):
    async def dependency(request: Request):
        await check(key=f"rl:{name}:{request.client.host}", window=window, limit=limit)
    return dependency
