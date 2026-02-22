from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.use_cases.process_manager import ProcessManagerUseCase
from src.domain.repositories.base import BaseRepository
from src.domain.repositories.task_queue import BaseTaskQueue
from src.infrastructure.database.connection import get_db_session
from src.infrastructure.database.repositories.process_repo import ProcessRepository
from src.infrastructure.messaging.taskiq_queue import TaskiqTaskQueue


def get_process_repository(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> BaseRepository:
    return ProcessRepository(session)


def get_task_queue() -> BaseTaskQueue:
    return TaskiqTaskQueue()


def get_process_manager_use_case(
    repository: Annotated[BaseRepository, Depends(get_process_repository)],
    queue: Annotated[BaseTaskQueue, Depends(get_task_queue)],
) -> ProcessManagerUseCase:
    return ProcessManagerUseCase(repository=repository, queue=queue)
