from uuid import uuid4

from src.domain.entities.process import ProcessEntity


def test_process_entity_creation():
    """Testa a criação de uma entidade de processo válida."""
    process_id = uuid4()
    entity = ProcessEntity(id=process_id, name="Test Process", status="PENDING")

    assert entity.id == process_id
    assert entity.name == "Test Process"
    assert entity.status == "PENDING"
    assert entity.result is None


def test_process_entity_default_status():
    """Testa se o status padrão é PENDING."""
    entity = ProcessEntity(name="Test Process")
    assert entity.status == "PENDING"
