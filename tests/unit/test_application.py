from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from src.application.use_cases.dtos import ProcessCreateInput
from src.application.use_cases.process_manager import ProcessManagerUseCase
from src.domain.entities.process import ProcessEntity


@pytest.fixture
def mock_repository():
    repo = AsyncMock()
    # Setup default return values
    repo.create.side_effect = lambda entity: ProcessEntity(
        id=uuid4(), name=entity.name, status=entity.status
    )
    return repo


@pytest.fixture
def mock_queue():
    return AsyncMock()


@pytest.mark.asyncio
async def test_create_process(mock_repository, mock_queue):
    """Testa a criação de um processo e o enfileiramento da task."""
    use_case = ProcessManagerUseCase(repository=mock_repository, queue=mock_queue)
    input_data = ProcessCreateInput(name="Test Process")

    result = await use_case.create_process(input_data)

    # Verifica se o repositório foi chamado
    mock_repository.create.assert_called_once()
    created_entity = mock_repository.create.call_args[0][0]
    assert created_entity.name == "Test Process"
    assert created_entity.status == "PENDING"

    # Verifica se a task foi enfileirada
    mock_queue.enqueue_process.assert_called_once_with(str(result.id))

    # Verifica o resultado
    assert result.name == "Test Process"
    assert result.status == "PENDING"
    assert result.id is not None


@pytest.mark.asyncio
async def test_get_process_found(mock_repository, mock_queue):
    """Testa a busca de um processo existente."""
    process_id = uuid4()
    mock_entity = ProcessEntity(id=process_id, name="Test", status="COMPLETED")
    mock_repository.get_by_id.return_value = mock_entity

    use_case = ProcessManagerUseCase(repository=mock_repository, queue=mock_queue)
    result = await use_case.get_process(process_id)

    assert result is not None
    assert result.id == process_id
    assert result.name == "Test"
    assert result.status == "COMPLETED"


@pytest.mark.asyncio
async def test_get_process_not_found(mock_repository, mock_queue):
    """Testa a busca de um processo inexistente."""
    mock_repository.get_by_id.return_value = None

    use_case = ProcessManagerUseCase(repository=mock_repository, queue=mock_queue)
    result = await use_case.get_process(uuid4())

    assert result is None


@pytest.mark.asyncio
async def test_list_processes(mock_repository, mock_queue):
    """Testa a listagem de processos."""
    mock_entities = [
        ProcessEntity(id=uuid4(), name="Test 1", status="PENDING"),
        ProcessEntity(id=uuid4(), name="Test 2", status="COMPLETED"),
    ]
    mock_repository.get_all.return_value = mock_entities

    use_case = ProcessManagerUseCase(repository=mock_repository, queue=mock_queue)
    result = await use_case.list_processes(skip=0, limit=10)

    assert len(result) == 2
    assert result[0].name == "Test 1"
    assert result[1].name == "Test 2"
    mock_repository.get_all.assert_called_once_with(0, 10)
