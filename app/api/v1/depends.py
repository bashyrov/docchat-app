from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.database.db import AsyncSessionDep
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