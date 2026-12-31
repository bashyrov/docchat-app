from fastapi import APIRouter, UploadFile, Depends

from app.api.v1.depends import (
    CurrentUserDep,
    DocumentServiceDep,
    UploadFilePdfDep,
)
from app.core.app_limiters import upload_limiter
from app.core.config import settings
from app.schemas.document_schemas import DocumentReadResponse

documents_router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

@documents_router.post(
    "/upload",
    response_model=DocumentReadResponse,
    dependencies=[
        Depends(upload_limiter(name="upload", limit=settings.UPLOAD_RATE_LIMIT_PH, window=3600))
    ]
)
async def upload(file: UploadFilePdfDep, current_user: CurrentUserDep, document_service: DocumentServiceDep):
    return await document_service.create(data=file, user_id=current_user.id)
