from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import EmailExistException, DomainException
from app.models import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: int) -> User | None:
        return await self.session.get(User, user_id)

    async def get_by_email(self, user_email: str) -> User | None:
        stmt = select(User).where(User.email == user_email)

        return await self.session.scalar(stmt)

    async def create(self, user_data: dict[str,str]):
        new_user = User(**user_data)
        self.session.add(new_user)
        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise EmailExistException
        except Exception:
            raise DomainException

        await self.session.refresh(new_user)

        return new_user
