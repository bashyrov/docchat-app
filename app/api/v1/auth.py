from fastapi import APIRouter, Depends
from app.api.v1.depends import AuthServiceDep, LoginFormDep
from app.core.app_limiters import rate_limiter
from app.core.config import settings
from app.schemas.auth_schemas import UserRegisterSchema, TokenPairSchemaResponse
from app.schemas.user_schemas import UserReadResponse

auth_router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@auth_router.post(
    "/register",
    response_model=UserReadResponse,
    status_code=201,
    dependencies=[Depends(rate_limiter("register", settings.AUTH_RATE_LIMIT_PM, 60))]
)
async def register(form_data: UserRegisterSchema, auth_service: AuthServiceDep):
    return await auth_service.register(data=form_data)


@auth_router.post(
    "/login",
    response_model=TokenPairSchemaResponse,
    dependencies=[Depends(rate_limiter("login", settings.AUTH_RATE_LIMIT_PM, 60))]
)
async def login(form_data: LoginFormDep, auth_service: AuthServiceDep):
    return await auth_service.login(data=form_data)
