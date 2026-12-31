from fastapi import UploadFile
from app.core.exceptions import FilenameException, DocumentNotFoundException
from app.models import Document
from app.repositories.document_repository import DocumentRepository
from app.services.r2_service import R2Service, default_r2_service


class DocumentService:
    def __init__(self, document_repository: DocumentRepository, r2_service: R2Service = default_r2_service):
        self.document_repository = document_repository
        self.r2_service = r2_service

    async def create(self, data: UploadFile, user_id: int) -> Document:
        if not data.filename:
            raise FilenameException

        key = await self.r2_service.save(user_id=user_id, file=data.file)
        try:
            new_file = await self.document_repository.create(user_id=user_id, key=key, filename=data.filename)
        except Exception as e:
            await self.r2_service.delete(key=key)
            raise

        #celery.task.delay()

        return new_file

    async def get_all(self, user_id: int, per_page: int, page_num: int) -> dict:

        total, documents = await self.document_repository.get_all(user_id=user_id, per_page=per_page, page_num=page_num)

        return {
            "total": total,
            "documents": documents,
            "next_page": page_num + 1 if (page_num * per_page) < total else None,
            "prev_page": page_num - 1 if page_num > 1 else None
        }

    async def get_by_id(self, document_id: int, user_id: int) -> Document:
        document = await self.document_repository.get_by_id(document_id=document_id, user_id=user_id)

        if not document:
            raise DocumentNotFoundException

        return document
