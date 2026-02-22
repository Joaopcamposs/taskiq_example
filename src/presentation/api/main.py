from contextlib import asynccontextmanager

from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from taskiq_fastapi import init

from src.core.config import settings
from src.infrastructure.messaging.broker import broker
from src.presentation.api.routes import processes


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Gerencia startup/shutdown sem usar os eventos depreciados."""
    if not broker.is_worker_process:
        await broker.startup()
    try:
        yield
    finally:
        if not broker.is_worker_process:
            await broker.shutdown()


def create_app() -> FastAPI:
    """
    Cria e configura a aplicação FastAPI.
    """
    app = FastAPI(
        title=settings.PROJECT_NAME,
        debug=settings.DEBUG,
        lifespan=lifespan,
    )

    # Instrumentação Prometheus
    Instrumentator().instrument(app).expose(app)

    # Configuração do TaskIQ
    init(broker, "src.presentation.api.main:app")

    # Rotas
    app.include_router(processes.router)

    return app


app = create_app()
