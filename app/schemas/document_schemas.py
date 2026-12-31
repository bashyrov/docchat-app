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
    next_page: int | None
    prev_page: int | None
    total: int