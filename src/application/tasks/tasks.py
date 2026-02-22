from src.application.use_cases.process_execution import ProcessExecutionUseCase
from src.infrastructure.database.connection import async_session_maker
from src.infrastructure.database.repositories.process_repo import ProcessRepository
from src.infrastructure.messaging.broker import broker


@broker.task
async def process_task(process_id_str: str) -> None:
    """
    Tarefa assíncrona que processa o registro.
    Chama o caso de uso de processamento.
    """
    async with async_session_maker() as session:
        repo = ProcessRepository(session)
        use_case = ProcessExecutionUseCase(repo)
        await use_case.execute(process_id_str)
