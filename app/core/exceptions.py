class DomainException(Exception):
    def __init__(self, message: str = "Internal Error", status_code: int = 500):
        self.status_code = status_code
        self.message = message
        super().__init__(message, status_code)


class EmailExistException(DomainException):
    def __init__(self, status_code: int = 409, message: str = "Email already exist."):
        super().__init__(message, status_code)

class InvalidCredentialsException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Invalid credentials."):
        super().__init__(message, status_code)

class TokenExpiredException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Token expired."):
        super().__init__(message, status_code)

class InvalidTokenException(DomainException):
    def __init__(self, status_code: int = 401, message: str = "Invalid token."):
        super().__init__(message, status_code)

class StorageException(DomainException):
    def __init__(self, status_code: int = 503, message: str = "S3 Storage exception."):
        super().__init__(message, status_code)

class StoredFileNotFoundException(DomainException):
    def __init__(self, status_code: int = 503, message: str = "S3 Storage file not found."):
        super().__init__(message, status_code)

class FileUploadException(DomainException):
    def __init__(self, status_code: int = 503, message: str = "File upload exception."):
        super().__init__(message, status_code)

class FilenameException(DomainException):
    def __init__(self, status_code: int = 422, message: str = "FilenameException exception."):
        super().__init__(message, status_code)

