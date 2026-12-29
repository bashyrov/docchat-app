from fastapi import APIRouter
from fastapi.security import OAuth2PasswordRequestForm

from app.api.v1.depends import UserServiceDep
from app.schemas.auth_schemas import UserRegisterSchema
from app.schemas.user_schemas import UserReadResponse

auth_router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

oauth2_form = OAuth2PasswordRequestForm

@auth_router.post("/register", response_model=UserReadResponse, status_code=201)
async def register(form_data: UserRegisterSchema, user_service: UserServiceDep):
    return await user_service.create(data=form_data)
