class DomainException(Exception):
    def __init__(self, message: str = "Internal server error.", status_code: int = 500):
        self.status_code = status_code
        self.message = message
        super().__init__(message, status_code)


class EmailExistException(DomainException):
    def __init__(self, status_code: int = 409, message: str = "Email already exists."):
        super().__init__(message, status_code)

class InvalidCredentialsException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Invalid credentials."):
        super().__init__(message, status_code)

class TokenExpiredException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Token has expired."):
        super().__init__(message, status_code)

class InvalidTokenException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Invalid token."):
        super().__init__(message, status_code)

class StorageException(DomainException):
    def __init__(self, status_code: int = 503, message: str = "File storage is unavailable."):
        super().__init__(message, status_code)

class StoredFileNotFoundException(DomainException):
    def __init__(self, status_code: int = 404, message: str = "File not found."):
        super().__init__(message, status_code)

class FileSavingException(DomainException):
    def __init__(self, status_code: int = 500, message: str = "Failed to save the document."):
        super().__init__(message, status_code)

class FilenameException(DomainException):
    def __init__(self, status_code: int = 422, message: str = "File name is missing."):
        super().__init__(message, status_code)

class FileUploadException(DomainException):
    def __init__(self, status_code: int = 422, message: str = "Only PDF files up to 10 MB are accepted."):
        super().__init__(message, status_code)

class DocumentNotFoundException(DomainException):
    def __init__(self, status_code: int = 404, message: str = "Document not found."):
        super().__init__(message, status_code)



