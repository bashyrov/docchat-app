from app.core.exceptions import InvalidCredentialsException, EmailExistException
from app.core.jwt_manager import JWTManager, default_jwt
from app.core.security import validate_password, hash_password
from app.models import User
from app.repositories.token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schemas import UserRegisterSchema


class AuthService:
    def __init__(
        self,
        user_repository: UserRepository,
        refresh_token_repository: RefreshTokenRepository,
        jwt_manager: JWTManager = default_jwt
    ):
        self.user_repository = user_repository
        self.jwt_manager = jwt_manager
        self.refresh_token_repository = refresh_token_repository


    async def register(self, data: UserRegisterSchema) -> User:
        user_exist = await self.user_repository.get_by_email(user_email=data.email)

        if user_exist:
            raise EmailExistException

        user_data = data.model_dump(exclude={"password"})
        user_data["hashed_password"] = hash_password(password=data.password)
        new_user = await self.user_repository.create(user_data=user_data)

        return new_user


    async def login(self, data) -> dict[str,str]:
        user_obj = await self.user_repository.get_by_email(
            user_email=data.username
        )

        if not user_obj:
            validate_password(password=data.password)
            raise InvalidCredentialsException

        valid_creds = validate_password(password=data.password, hashed_password=user_obj.hashed_password)

        if not valid_creds:
            raise InvalidCredentialsException

        token_pair = self.jwt_manager.create_token_pair(user_id=user_obj.id)
        refresh_token_data = token_pair["refresh_token_data"]
        await self.refresh_token_repository.create(
            token_data={
                **{k: v for k, v in refresh_token_data.items() if k != "refresh_token"},
                "user_id": user_obj.id
            }
        )

        return {
            "access_token": token_pair["access_token"],
            "refresh_token": refresh_token_data["refresh_token"]
        }

