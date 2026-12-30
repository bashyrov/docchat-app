from fastapi import APIRouter
from app.api.v1.depends import UserServiceDep, AuthServiceDep, LoginFormDep
from app.schemas.auth_schemas import UserRegisterSchema, TokenPairSchemaResponse
from app.schemas.user_schemas import UserReadResponse

auth_router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@auth_router.post("/register", response_model=UserReadResponse, status_code=201)
async def register(form_data: UserRegisterSchema, user_service: UserServiceDep):
    return await user_service.create(data=form_data)


@auth_router.post("/login", response_model=TokenPairSchemaResponse)
async def register(form_data: LoginFormDep, auth_service: AuthServiceDep):
    return await auth_service.login(data=form_data)
