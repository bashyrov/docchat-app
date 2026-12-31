from fastapi import APIRouter, UploadFile, Depends

from app.api.v1.depends import (
    CurrentUserDep,
    DocumentServiceDep,
    UploadFilePdfDep,
    PaginationDep,
)
from app.core.app_limiters import upload_limiter
from app.core.config import settings
from app.schemas.document_schemas import DocumentReadResponse, DocumentListResponse

documents_router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

@documents_router.post(
    "/",
    response_model=DocumentReadResponse,
    dependencies=[
        Depends(upload_limiter(name="upload", limit=settings.UPLOAD_RATE_LIMIT_PH, window=3600))
    ]
)
async def upload(file: UploadFilePdfDep, current_user: CurrentUserDep, document_service: DocumentServiceDep):
    return await document_service.create(data=file, user_id=current_user.id)

@documents_router.get("/", response_model=DocumentListResponse)
async def get_my_documents(current_user: CurrentUserDep, document_service: DocumentServiceDep, pagination: PaginationDep):
    return await document_service.get_all(
        user_id=current_user.id,
        per_page=pagination["per_page"],
        page_num=pagination["page_num"]
    )

@documents_router.get("/{document_id}",response_model=DocumentReadResponse)
async def get_specific_document(document_id: int, current_user: CurrentUserDep, document_service: DocumentServiceDep):
    return await document_service.get_by_id(document_id=document_id, user_id=current_user.id)