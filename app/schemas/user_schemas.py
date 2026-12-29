import datetime

from pydantic import BaseModel


class UserReadResponse(BaseModel):
    id: int
    email: str
    created_at: datetime.datetime