import datetime

from pydantic import BaseModel

from app.models.documents import DocumentStatusEnum


class DocumentReadResponse(BaseModel):
    id: int
    filename: str
    status: DocumentStatusEnum
    created_at: datetime.datetime