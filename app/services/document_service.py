from fastapi import UploadFile

from app.core.exceptions import FilenameException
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

        try:
            key = await self.r2_service.save(user_id=user_id, file=data.file)
            new_file = await self.document_repository.create(user_id=user_id, key=key, filename=data.filename)
        except Exception as e:
            await self.r2_service.delete(key=key)
            raise

        #celery.task.delay()

        return new_file

