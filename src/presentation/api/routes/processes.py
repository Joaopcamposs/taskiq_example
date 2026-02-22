from collections.abc import Sequence
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status

from src.application.use_cases.dtos import ProcessCreateInput, ProcessOutput
from src.application.use_cases.process_manager import ProcessManagerUseCase
from src.presentation.api.dependencies import get_process_manager_use_case

router = APIRouter(prefix="/processes", tags=["processes"])


@router.post("/", response_model=ProcessOutput, status_code=status.HTTP_201_CREATED)
async def create_process(
    data: ProcessCreateInput,
    use_case: Annotated[ProcessManagerUseCase, Depends(get_process_manager_use_case)],
) -> ProcessOutput:
    """
    Cria um novo processo de trabalho e retorna seu estado inicial PENDING.
    """
    return await use_case.create_process(data)


@router.get("/{process_id}", response_model=ProcessOutput)
async def get_process(
    process_id: UUID,
    use_case: Annotated[ProcessManagerUseCase, Depends(get_process_manager_use_case)],
) -> ProcessOutput:
    """
    Retorna o estado atual de um processo pelo ID.
    """
    process = await use_case.get_process(process_id)
    if not process:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Process not found",
        )
    return process  # pragma: no cover


@router.get("/", response_model=Sequence[ProcessOutput])
async def list_processes(
    use_case: Annotated[ProcessManagerUseCase, Depends(get_process_manager_use_case)],
    skip: int = 0,
    limit: int = 100,
) -> Sequence[ProcessOutput]:
    """
    Lista todos os processos.
    """
    return await use_case.list_processes(skip, limit)
