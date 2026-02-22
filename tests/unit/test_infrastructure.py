from unittest.mock import AsyncMock, patch
from uuid import uuid4

import pytest

from src.application.tasks.tasks import process_task
from src.domain.entities.process import ProcessEntity
from src.presentation.api.main import create_app, lifespan


@pytest.mark.asyncio
async def test_process_task_success():
    """Testa a execução com sucesso da tarefa de processamento."""
    process_id = uuid4()

    # Mocks
    mock_entity = ProcessEntity(id=process_id, name="Task Test", status="PENDING")

    mock_repo = AsyncMock()
    mock_repo.get_by_id.return_value = mock_entity

    mock_session = AsyncMock()

    with patch("src.application.tasks.tasks.async_session_maker") as mock_maker:
        # Configurar o context manager assíncrono
        mock_maker.return_value.__aenter__.return_value = mock_session

        with (
            patch("src.application.tasks.tasks.ProcessRepository", return_value=mock_repo),
            patch("asyncio.sleep", new_callable=AsyncMock),
        ):
            # Executar task
            await process_task(str(process_id))

            # Verificações
            mock_repo.get_by_id.assert_called_once_with(process_id)
            assert mock_repo.update.call_count == 2

            # Verifica a segunda atualização (COMPLETED) no mesmo objeto
            final_entity = mock_repo.update.call_args_list[1][0][0]
            assert final_entity.status == "COMPLETED"
            assert "successfully" in final_entity.result


@pytest.mark.asyncio
async def test_process_task_entity_not_found():
    """Testa a execução da tarefa quando a entidade não é encontrada."""
    process_id = uuid4()

    mock_repo = AsyncMock()
    mock_repo.get_by_id.return_value = None

    mock_session = AsyncMock()

    with patch("src.application.tasks.tasks.async_session_maker") as mock_maker:
        mock_maker.return_value.__aenter__.return_value = mock_session

        with patch("src.application.tasks.tasks.ProcessRepository", return_value=mock_repo):
            # Executar task
            await process_task(str(process_id))

            # Verificações
            mock_repo.get_by_id.assert_called_once_with(process_id)
            mock_repo.update.assert_not_called()


@pytest.mark.asyncio
async def test_lifespan_starts_and_stops_broker():
    """Garante que o lifespan chama startup/shutdown do broker quando não é worker."""
    app = create_app()
    with (
        patch("src.presentation.api.main.broker.is_worker_process", False, create=True),
        patch("src.presentation.api.main.broker.startup", new=AsyncMock()) as mock_start,
        patch("src.presentation.api.main.broker.shutdown", new=AsyncMock()) as mock_stop,
    ):
        async with lifespan(app):
            mock_start.assert_awaited_once()

        mock_stop.assert_awaited_once()
