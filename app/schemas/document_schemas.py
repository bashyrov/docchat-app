import datetime

from pydantic import BaseModel


class DocumentReadResponse(BaseModel):
    id: int
    filename: str
    created_at: datetime.datetime