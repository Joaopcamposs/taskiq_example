from src.application.tasks.tasks import process_task
from src.domain.repositories.task_queue import BaseTaskQueue


class TaskiqTaskQueue(BaseTaskQueue):
    """
    Implementação da fila de mensagens acoplada ao broker TaskIQ.
    """

    async def enqueue_process(self, process_id_str: str) -> None:
        """Enfileira a task através do kicker do TaskIQ."""
        await process_task.kiq(process_id_str)
