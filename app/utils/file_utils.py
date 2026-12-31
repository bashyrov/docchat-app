from fastapi import UploadFile

from app.core.exceptions import FileUploadException


def validate_pdf(file: UploadFile):

    bytes_in_mb = 1_000_000
    accepted_size_mb = 10

    if  not all(
        [
            file.content_type == "application/pdf",
            file.filename.endswith(".pdf"),
            int(file.size) if file.size else 0 < bytes_in_mb*accepted_size_mb
        ]
    ):
        raise FileUploadException

    return file
