from uuid import uuid4

from src.core.exceptions import DomainError, ResourceNotFoundError


def test_domain_exception():
    """Testa a exceção base de domínio."""
    exc = DomainError("test error")
    assert exc.message == "test error"
    assert str(exc) == "test error"


def test_resource_not_found_exception():
    """Testa a exceção de recurso não encontrado."""
    process_id = uuid4()
    exc = ResourceNotFoundError("Process", process_id)
    assert exc.message == f"Process with identifier {process_id} not found."
    assert str(exc) == exc.message
