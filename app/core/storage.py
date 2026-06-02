"""Abstração de storage: local ou MinIO."""

import uuid
from pathlib import Path

import aiofiles
from minio import Minio

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)


class LocalStorage:
    def __init__(self, base_path: str) -> None:
        self.base = Path(base_path)
        self.base.mkdir(parents=True, exist_ok=True)

    async def save(self, data: bytes, filename: str) -> str:
        key = f"{uuid.uuid4().hex}_{filename}"
        dest = self.base / key
        async with aiofiles.open(dest, "wb") as f:
            await f.write(data)
        logger.info("file_saved", path=str(dest))
        return key

    async def read(self, key: str) -> bytes:
        async with aiofiles.open(self.base / key, "rb") as f:
            return await f.read()

    async def delete(self, key: str) -> None:
        (self.base / key).unlink(missing_ok=True)


class MinioStorage:
    def __init__(self) -> None:
        self.client = Minio(
            settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=not settings.app_debug,
        )
        self.bucket = settings.minio_bucket
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    async def save(self, data: bytes, filename: str) -> str:
        import io
        key = f"{uuid.uuid4().hex}_{filename}"
        self.client.put_object(self.bucket, key, io.BytesIO(data), len(data))
        return key

    async def read(self, key: str) -> bytes:
        response = self.client.get_object(self.bucket, key)
        return response.read()

    async def delete(self, key: str) -> None:
        self.client.remove_object(self.bucket, key)


def get_storage() -> LocalStorage | MinioStorage:
    if settings.storage_backend == "minio":
        return MinioStorage()
    return LocalStorage(settings.storage_local_path)


storage = get_storage()
