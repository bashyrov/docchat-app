import datetime
import uuid
from enum import StrEnum
from app.core.config import settings
from app.core.exceptions import TokenExpiredException, InvalidTokenException
from app.repositories.user_repository import UserRepository
import jwt

class JWTTokenTypeEnum(StrEnum):

    ACCESS = "access"
    REFRESH = "refresh"


class JWTManager:
    def __init__(
        self,
        algorithm: str = settings.JWT_ALGORITHM,
        secret_key: str = settings.SECRET_KEY,
    ):
        self._algorithm = algorithm
        self._secret_key = secret_key

    def create_access_token(self, user_id: int) -> str:
        created_at = datetime.datetime.now(datetime.timezone.utc)
        expires_at = created_at + datetime.timedelta(minutes=settings.ACCESS_TOKEN_LIFE_MIN)

        payload = {
            "sub": str(user_id),
            "type": JWTTokenTypeEnum.ACCESS,
            "exp": expires_at,
            "iat": created_at
        }

        return jwt.encode(key=self._secret_key, payload=payload, algorithm=self._algorithm)

    def create_refresh_token(self, user_id: int) -> dict:
        created_at = datetime.datetime.now(datetime.timezone.utc)
        expires_at = created_at + datetime.timedelta(
            minutes=settings.REFRESH_TOKEN_LIFE_MIN
        )
        jti = str(uuid.uuid4())

        payload = {
            "sub": str(user_id),
            "type": JWTTokenTypeEnum.REFRESH,
            "exp": expires_at,
            "iat": created_at,
            "jti": jti
        }

        return {
            "refresh_token": jwt.encode(key=self._secret_key, payload=payload, algorithm=self._algorithm),
            "expires_at": expires_at,
            "jti": jti
        }

    def decode_token(self, token: str, expected_type: JWTTokenTypeEnum) -> dict:
        try:
            payload = jwt.decode(jwt=token, algorithms=[self._algorithm], key=self._secret_key)
        except jwt.ExpiredSignatureError:
            raise TokenExpiredException
        except jwt.InvalidTokenError:
            raise InvalidTokenException

        if payload["type"] != expected_type:
            raise InvalidTokenException

        user_data = {
            "user_id": payload["sub"],
        }

        if expected_type == JWTTokenTypeEnum.REFRESH:
            user_data["jti"] = payload["jti"]

        return user_data

    def create_token_pair(self, user_id: int):
        access_token = self.create_access_token(user_id=user_id)
        refresh_token_data = self.create_refresh_token(user_id=user_id)

        return {
            "access_token": access_token,
            "refresh_token_data": refresh_token_data
        }

default_jwt = JWTManager()