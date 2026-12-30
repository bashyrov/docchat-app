import datetime
import uuid

from pwdlib import PasswordHash

from app.core.config import settings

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