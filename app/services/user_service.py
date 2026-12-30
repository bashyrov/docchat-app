from app.core.exceptions import EmailExistException
from app.core.security import hash_password
from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schemas import UserRegisterSchema


class UserService:
    def __init__(self, repository: UserRepository):
        self.user_repository = repository
