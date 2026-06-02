"""Exceções de domínio da aplicação."""

from http import HTTPStatus


class AppException(Exception):
    """Base para todas as exceções de negócio."""

    status_code: int = HTTPStatus.INTERNAL_SERVER_ERROR
    detail: str = "Erro interno."

    def __init__(self, detail: str | None = None, status_code: int | None = None) -> None:
        self.detail = detail or self.__class__.detail
        self.status_code = status_code or self.__class__.status_code
        super().__init__(self.detail)


class NotFoundError(AppException):
    status_code = HTTPStatus.NOT_FOUND
    detail = "Recurso não encontrado."


class UnauthorizedError(AppException):
    status_code = HTTPStatus.UNAUTHORIZED
    detail = "Credenciais inválidas."


class ForbiddenError(AppException):
    status_code = HTTPStatus.FORBIDDEN
    detail = "Acesso negado."


class ConflictError(AppException):
    status_code = HTTPStatus.CONFLICT
    detail = "Conflito: recurso já existe."


class ValidationError(AppException):
    status_code = HTTPStatus.UNPROCESSABLE_ENTITY
    detail = "Dados inválidos."


class BusinessError(AppException):
    status_code = HTTPStatus.BAD_REQUEST
    detail = "Regra de negócio violada."
