from typing import Any


class DomainError(Exception):
    """
    Exceção base para erros de domínio.
    """

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)


class ResourceNotFoundError(DomainError):
    """
    Lançada quando um recurso não é encontrado.
    """

    def __init__(self, resource: str, identifier: Any) -> None:
        super().__init__(f"{resource} with identifier {identifier} not found.")
