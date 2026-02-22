from uuid import UUID

from src.domain.entities.process import ProcessEntity
from src.domain.repositories.base import BaseRepository


class ProcessExecutionUseCase:
    """
    Caso de uso responsável por processar e completar a tarefa demorada.
    """

    def __init__(self, repository: BaseRepository[ProcessEntity]):
        self._repository = repository

    async def execute(self, process_id_str: str) -> None:
        """
        Executa a lógica de negócio do processamento.
        """
        process_id = UUID(process_id_str)
        entity = await self._repository.get_by_id(process_id)

        if not entity:
            return

        # Atualiza status para PROCESSING
        entity.status = "PROCESSING"
        await self._repository.update(entity)

        # A lógica real seria executada aqui. Para este exemplo usaremos delay.
        # Simula trabalho demorado
        import asyncio

        await asyncio.sleep(5)

        # Atualiza status para COMPLETED
        entity.status = "COMPLETED"
        entity.result = f"Processed {entity.name} successfully!"
        await self._repository.update(entity)
