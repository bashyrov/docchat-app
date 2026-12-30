from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import DomainException
from app.models import RefreshToken


class RefreshTokenRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, token_data: dict) -> None:
        new_token = RefreshToken(**token_data)

        self.session.add(new_token)
        try:
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise DomainException

        await self.session.refresh(new_token)

        return None


