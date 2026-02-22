import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.process import ProcessEntity
from src.infrastructure.database.repositories.process_repo import ProcessRepository


@pytest.fixture
def process_repo(db_session: AsyncSession):
    return ProcessRepository(db_session)


@pytest.mark.asyncio
async def test_repository_create_and_get(process_repo: ProcessRepository):
    """Testa criação e busca no repositório real."""
    entity = ProcessEntity(name="Repo Test Create", status="PENDING")

    # Criar
    created = await process_repo.create(entity)
    assert created.id is not None
    assert created.name == "Repo Test Create"

    # Buscar
    fetched = await process_repo.get_by_id(created.id)
    assert fetched is not None
    assert fetched.id == created.id
    assert fetched.name == "Repo Test Create"


@pytest.mark.asyncio
async def test_repository_update(process_repo: ProcessRepository):
    """Testa atualização de entidade no repositório."""
    # Criar
    entity = ProcessEntity(name="Repo Test Update", status="PENDING")
    created = await process_repo.create(entity)

    # Atualizar
    created.status = "COMPLETED"
    created.result = "Success"
    updated = await process_repo.update(created)

    assert updated.status == "COMPLETED"
    assert updated.result == "Success"

    # Verificar no banco
    fetched = await process_repo.get_by_id(created.id)
    assert fetched.status == "COMPLETED"
    assert fetched.result == "Success"


@pytest.mark.asyncio
async def test_repository_delete(process_repo: ProcessRepository):
    """Testa exclusão de entidade no repositório."""
    entity = ProcessEntity(name="Repo Test Delete", status="PENDING")
    created = await process_repo.create(entity)

    # Deletar
    success = await process_repo.delete(created.id)
    assert success is True

    # Verificar
    fetched = await process_repo.get_by_id(created.id)
    assert fetched is None


@pytest.mark.asyncio
async def test_repository_get_all(process_repo: ProcessRepository):
    """Testa listagem no repositório."""
    await process_repo.create(ProcessEntity(name="Repo List 1"))
    await process_repo.create(ProcessEntity(name="Repo List 2"))

    results = await process_repo.get_all(skip=0, limit=10)
    assert len(results) >= 2
