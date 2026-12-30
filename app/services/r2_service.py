import uuid
from typing import BinaryIO

from app.managers.r2_manager import R2Manager, default_r2


class R2Service:
    def __init__(self, r2_manager: R2Manager = default_r2):
        self.r2_manager = r2_manager

    @staticmethod
    def generate_file_name(user_id: int, file_start: str = "documents") -> str:
        return f"{file_start}/{user_id}/{uuid.uuid4()}.pdf"

    async def save(self, user_id: int, file: BinaryIO, content_type: str = "application/pdf") -> str:
        key = self.generate_file_name(user_id=user_id)
        await self.r2_manager.save(file=file, key=key, content_type=content_type)
        return key

    async def get(self, key: str) -> bytes:
        return await self.r2_manager.get(key=key)

    async def delete(self, key: str) -> None:
        return await self.r2_manager.delete(key=key)

default_r2_service = R2Service()
