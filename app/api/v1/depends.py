from typing import Annotated

from fastapi import Depends

from app.database.db import AsyncSessionDep
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def get_user_repository(session: AsyncSessionDep) -> UserRepository:
    return UserRepository(session=session)

UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]

def get_user_service(repository: UserRepositoryDep) -> UserService:
    return UserService(repository=repository)

UserServiceDep = Annotated[UserService, Depends(get_user_service)]