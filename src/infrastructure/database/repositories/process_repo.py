from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.process import ProcessEntity
from src.domain.repositories.base import BaseRepository
from src.infrastructure.database.models.base import ProcessRecord


class ProcessRepository(BaseRepository[ProcessEntity]):
    """
    Repositório de banco de dados para a entidade ProcessEntity.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_by_id(self, entity_id: UUID) -> ProcessEntity | None:
        stmt = select(ProcessRecord).where(ProcessRecord.id == entity_id)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if not model:
            return None
        return ProcessEntity.model_validate(model)

    async def get_all(self, skip: int = 0, limit: int = 100) -> Sequence[ProcessEntity]:
        result = await self._session.execute(select(ProcessRecord).offset(skip).limit(limit))
        models = result.scalars().all()
        return [ProcessEntity.model_validate(model) for model in models]

    async def create(self, entity: ProcessEntity) -> ProcessEntity:
        model = ProcessRecord(name=entity.name, status=entity.status, result=entity.result)
        self._session.add(model)
        await self._session.commit()
        await self._session.refresh(model)
        return ProcessEntity.model_validate(model)

    async def update(self, entity: ProcessEntity) -> ProcessEntity:
        if not entity.id:
            raise ValueError("Entity ID is required for update")  # pragma: no cover

        stmt = select(ProcessRecord).where(ProcessRecord.id == entity.id)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"Entity with id {entity.id} not found")  # pragma: no cover

        model.name = entity.name
        model.status = entity.status
        model.result = entity.result

        await self._session.commit()
        await self._session.refresh(model)
        return ProcessEntity.model_validate(model)

    async def delete(self, entity_id: UUID) -> bool:
        stmt = select(ProcessRecord).where(ProcessRecord.id == entity_id)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if not model:
            return False  # pragma: no cover

        await self._session.delete(model)
        await self._session.commit()
        return True
