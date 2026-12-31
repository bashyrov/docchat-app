from fastapi import APIRouter, UploadFile

from app.api.v1.depends import CurrentUserDep, DocumentServiceDep, UploadFilePdfDep
from app.schemas.document_schemas import DocumentReadResponse

documents_router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

@documents_router.post("/upload", response_model=DocumentReadResponse)
async def upload(file: UploadFilePdfDep, current_user: CurrentUserDep, document_service: DocumentServiceDep):
    return await document_service.create(data=file, user_id=current_user.id)