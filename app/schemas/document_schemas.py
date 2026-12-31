import datetime

from pydantic import BaseModel

from app.models.documents import DocumentStatusEnum


class DocumentReadResponse(BaseModel):
    id: int
    filename: str
    status: DocumentStatusEnum
    created_at: datetime.datetime


class DocumentListResponse(BaseModel):
    documents: list[DocumentReadResponse]
    next_page: str | None
    prev_page: str | None
    total: int