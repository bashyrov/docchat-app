from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer

from app.core import jwt_manager
from app.core.exceptions import InvalidTokenException
from app.database.db import AsyncSessionDep
from app.models import User
from app.repositories.token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.user_service import UserService


def get_user_repository(session: AsyncSessionDep) -> UserRepository:
    return UserRepository(session=session)

UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]

def get_user_service(repository: UserRepositoryDep) -> UserService:
    return UserService(repository=repository)

UserServiceDep = Annotated[UserService, Depends(get_user_service)]

def get_refresh_token_repository(session: AsyncSessionDep) -> RefreshTokenRepository:
    return RefreshTokenRepository(session=session)

RefreshTokenRepositoryDep = Annotated[RefreshTokenRepository, Depends(get_refresh_token_repository)]

def get_auth_service(refresh_token_repository: RefreshTokenRepositoryDep, user_repository: UserRepositoryDep) -> AuthService:
    return AuthService(refresh_token_repository=refresh_token_repository, user_repository=user_repository)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

LoginFormDep = Annotated[OAuth2PasswordRequestForm, Depends()]

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(
    user_repository: UserRepositoryDep,
    token: Annotated[str, Depends(oauth2_bearer)],
) -> User:
    user_data = jwt_manager.default_jwt.decode_token(token=token, expected_type=jwt_manager.JWTTokenTypeEnum.ACCESS)
    user_obj = await user_repository.get_by_id(user_id=user_data["user_id"])

    if not user_obj:
        raise InvalidTokenException

    return user_obj

CurrentUserDep = Annotated[OAuth2PasswordBearer, Depends(get_current_user)]