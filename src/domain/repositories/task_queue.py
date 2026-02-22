from abc import ABC, abstractmethod


class BaseTaskQueue(ABC):
    """
    Interface para abstrair a mensageria e o enfileiramento de tarefas.
    """

    @abstractmethod
    async def enqueue_process(self, process_id_str: str) -> None:
        """Enfileira um ID de processo para ser executado."""
        pass  # pragma: no cover
