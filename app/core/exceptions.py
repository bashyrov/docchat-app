class DomainException(Exception):
    def __init__(self, message: str, status_code: int):
        self.status_code = status_code
        self.message = message
        super().__init__(message, status_code)


class EmailExistException(DomainException):
    def __init__(self, status_code: int, message: str = "Email already exist."):
        super().__init__(message, status_code)