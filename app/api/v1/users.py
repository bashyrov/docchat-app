from fastapi import APIRouter

from app.api.v1.depends import CurrentUserDep
from app.schemas.user_schemas import UserReadResponse

users_router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@users_router.get("/me",response_model=UserReadResponse)
async def get_me(current_user: CurrentUserDep):
    return current_user