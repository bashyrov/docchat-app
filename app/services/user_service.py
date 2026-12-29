from app.core.exceptions import EmailExistException
from app.core.security import hash_password
from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schemas import UserRegisterSchema


class UserService:
    def __init__(self, repository: UserRepository):
        self.user_repository = repository

    async def create(self, data: UserRegisterSchema) -> User:
        user_exist = await self.user_repository.get_by_email(user_email=data.email)

        if user_exist:
            raise EmailExistException

        user_data = data.model_dump(exclude={"password"})
        user_data["hashed_password"] = hash_password(password=data.password)
        new_user = await self.user_repository.create(user_data=user_data)

        return new_user