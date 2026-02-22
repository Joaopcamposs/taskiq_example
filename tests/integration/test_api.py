import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_process_endpoint(async_client: AsyncClient):
    """Testa o endpoint de criação de processo."""
    response = await async_client.post("/processes/", json={"name": "Integration Test Process"})

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Integration Test Process"
    assert data["status"] == "PENDING"
    assert "id" in data


@pytest.mark.asyncio
async def test_get_process_endpoint(async_client: AsyncClient):
    """Testa o endpoint de busca de processo por ID."""
    # Primeiro cria
    create_response = await async_client.post("/processes/", json={"name": "Get Test Process"})
    assert create_response.status_code == 201
    process_id = create_response.json()["id"]

    # Depois busca
    response = await async_client.get(f"/processes/{process_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == process_id
    assert data["name"] == "Get Test Process"


@pytest.mark.asyncio
async def test_get_process_not_found_endpoint(async_client: AsyncClient):
    """Testa o endpoint de busca com ID inexistente."""
    import uuid
    from unittest.mock import AsyncMock

    from src.application.use_cases.process_manager import ProcessManagerUseCase
    from src.presentation.api.dependencies import get_process_manager_use_case
    from src.presentation.api.main import app

    random_id = str(uuid.uuid4())

    # Mock the use case to return None
    mock_use_case = AsyncMock(spec=ProcessManagerUseCase)
    mock_use_case.get_process.return_value = None

    app.dependency_overrides[get_process_manager_use_case] = lambda: mock_use_case

    try:
        response = await async_client.get(f"/processes/{random_id}")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.pop(get_process_manager_use_case, None)


@pytest.mark.asyncio
async def test_list_processes_endpoint(async_client: AsyncClient):
    """Testa o endpoint de listagem de processos."""
    # Cria dois processos
    await async_client.post("/processes/", json={"name": "List Process 1"})
    await async_client.post("/processes/", json={"name": "List Process 2"})

    # Lista
    response = await async_client.get("/processes/?skip=0&limit=10")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2
