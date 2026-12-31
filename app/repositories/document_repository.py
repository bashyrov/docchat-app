from typing import Any, Sequence

from sqlalchemy import select, func, ScalarResult
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import FileSavingException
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
            raise FileSavingException

        await self.session.refresh(new_file)

        return new_file

    async def get_all(self, user_id: int, per_page: int, page_num: int) -> tuple[
        Any,
        Sequence[Document]
    ]:
        total = await self.session.scalar(
            select(func.count()).select_from(Document).where(Document.user_id == user_id)
        )

        stmt = select(Document).where(
            Document.user_id == user_id
        ).order_by(
            Document.created_at.desc()
        ).limit(
            per_page
        ).offset(
            (page_num - 1) * per_page
        )

        documents = await self.session.scalars(stmt)

        return total, documents.all()


    async def get_by_id(self, document_id: int, user_id: int) -> Document | None:
        return await self.session.scalar(
            select(Document).filter(Document.user_id == user_id, Document.id == document_id)
        )