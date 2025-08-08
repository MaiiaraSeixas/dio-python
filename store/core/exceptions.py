# Arquivo: store/core/exceptions.py

class BaseException(Exception):
    """Classe base para as exceções personalizadas."""
    message: str = "Internal Server Error"

    def __init__(self, message: str | None = None) -> None:
        if message:
            self.message = message


class NotFoundException(BaseException):
    """Exceção para recursos não encontrados (código 404)."""
    message = "Not Found"