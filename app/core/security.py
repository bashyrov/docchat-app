import datetime
import uuid

from fastapi import HTTPException
from pwdlib import PasswordHash
from starlette.requests import Request

from app.core.config import settings
from app.core.redis import redis

password_hash = PasswordHash.recommended()

DUMMY_PASSWORD = password_hash.hash(password="my-secret-password123!@#")

def hash_password(password: str) -> str:
    return password_hash.hash(password=password)

def validate_password(password: str, hashed_password: str = DUMMY_PASSWORD) -> bool:
    return password_hash.verify(password=password, hash=hashed_password)

def generate_uuid_token():
    return str(uuid.uuid4())

def count_token_expiration():
    return datetime.datetime.now(
        datetime.timezone.utc) + datetime.timedelta(
        minutes=settings.PASSWORD_RESET_TOKEN_LIFE_MIN
    )

def rate_limiter(name: str, limit: int, window: int):
    async def check(request: Request):
        key = f"rl:{name}:{request.client.host}"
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
    return check