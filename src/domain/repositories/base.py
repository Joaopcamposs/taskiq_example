from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Generic, TypeVar
from uuid import UUID

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    """
    Interface base para repositórios.
    """

    @abstractmethod
    async def get_by_id(self, entity_id: UUID) -> T | None:
        """Busca uma entidade pelo ID."""
        pass  # pragma: no cover

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> Sequence[T]:
        """Busca todas as entidades."""
        pass  # pragma: no cover

    @abstractmethod
    async def create(self, entity: T) -> T:
        """Cria uma nova entidade."""
        pass  # pragma: no cover

    @abstractmethod
    async def update(self, entity: T) -> T:
        """Atualiza uma entidade existente."""
        pass  # pragma: no cover

    @abstractmethod
    async def delete(self, entity_id: UUID) -> bool:
        """Deleta uma entidade."""
        pass  # pragma: no cover
