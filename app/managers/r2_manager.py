from typing import BinaryIO
from aioboto3 import Session
from app.core.config import settings


class R2Manager:
    def __init__(
        self,
        endpoint: str = settings.ENDPOINT_R2,
        bucket: str = settings.BUCKET_R2,
        access_key_id: str = settings.ACCESS_KEY_ID_R2,
        secret_access_key: str = settings.SECRET_ACCESS_KEY_R2,
        session: Session | None = None,
    ):
        self._endpoint = endpoint
        self._bucket = bucket
        self._session = session or Session(
            aws_access_key_id=access_key_id,
            aws_secret_access_key=secret_access_key,
        )

    def _client(self):
        return self._session.client(
            service_name="s3",
            endpoint_url=self._endpoint,
            region_name="auto",
        )

    async def save(self, file: BinaryIO, key: str, content_type: str = "application/pdf") -> None:
        async with self._client() as s3:
            await s3.upload_fileobj(
                file,
                self._bucket,
                key,
                ExtraArgs={"ContentType": content_type},
            )

    async def get(self, key: str) -> bytes:
        async with self._client() as s3:
            response = await s3.get_object(Bucket=self._bucket, Key=key)
            return await response["Body"].read()

    async def delete(self, key: str) -> None:
        async with self._client() as s3:
            await s3.delete_object(Bucket=self._bucket, Key=key)


default_r2 = R2Manager()