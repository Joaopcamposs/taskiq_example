from collections.abc import Sequence
from uuid import UUID

from src.application.use_cases.dtos import ProcessCreateInput, ProcessOutput
from src.domain.entities.process import ProcessEntity
from src.domain.repositories.base import BaseRepository
from src.domain.repositories.task_queue import BaseTaskQueue


class ProcessManagerUseCase:
    """
    Caso de uso responsável pelo gerenciamento de processos.
    """

    def __init__(self, repository: BaseRepository[ProcessEntity], queue: BaseTaskQueue):
        self._repository = repository
        self._queue = queue

    async def create_process(self, data: ProcessCreateInput) -> ProcessOutput:
        """
        Cria um novo processo e enfileira a tarefa assíncrona.
        """
        entity = ProcessEntity(name=data.name, status="PENDING")
        created_entity = await self._repository.create(entity)

        # Envia tarefa para a fila de mensagens
        await self._queue.enqueue_process(str(created_entity.id))

        return ProcessOutput.model_validate(created_entity)

    async def get_process(self, process_id: UUID) -> ProcessOutput | None:
        """
        Retorna o status de um processo.
        """
        entity = await self._repository.get_by_id(process_id)
        if not entity:
            return None
        return ProcessOutput.model_validate(entity)

    async def list_processes(self, skip: int = 0, limit: int = 100) -> Sequence[ProcessOutput]:
        """
        Lista todos os processos.
        """
        entities = await self._repository.get_all(skip, limit)
        return [ProcessOutput.model_validate(e) for e in entities]
