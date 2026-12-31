from typing import Annotated

from fastapi import Depends, UploadFile, Query
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer

from app.core import jwt_manager
from app.core.exceptions import InvalidTokenException
from app.database.db import AsyncSessionDep
from app.models import User
from app.repositories.document_repository import DocumentRepository
from app.repositories.token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.document_service import DocumentService
from app.services.user_service import UserService
from app.utils.file_utils import validate_pdf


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
    user_obj = await user_repository.get_by_id(user_id=int(user_data["user_id"]))

    if not user_obj:
        raise InvalidTokenException

    return user_obj

CurrentUserDep = Annotated[User, Depends(get_current_user)]

def get_document_repository(session: AsyncSessionDep) -> DocumentRepository:
    return DocumentRepository(session=session)

DocumentRepositoryDep = Annotated[DocumentRepository, Depends(get_document_repository)]

def get_document_service(document_repository: DocumentRepositoryDep) -> DocumentService:
    return DocumentService(document_repository=document_repository)

DocumentServiceDep = Annotated[DocumentService, Depends(get_document_service)]

UploadFilePdfDep = Annotated[UploadFile, Depends(validate_pdf)]


def get_pagination(
    per_page: int = Query(ge=10, default=10, le=100),
    page_num: int = Query(ge=1, default=1)
):
    return {
        "per_page": per_page,
        "page_num": page_num
    }

PaginationDep = Annotated[dict[str,int], Depends(get_pagination)]
