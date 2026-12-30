from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import FileUploadException
from app.models import Document


class DocumentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_id: int, key: str, filename: str) -> Document:
        new_file = Document(
            filename=filename,
            storage_key=key,
            user_id=user_id
        )
        self.session.add(new_file)
        try:
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise FileUploadException

        await self.session.refresh(new_file)

        return new_file