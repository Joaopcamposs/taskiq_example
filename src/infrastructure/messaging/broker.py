from taskiq_aio_pika import AioPikaBroker
from taskiq_redis import RedisAsyncResultBackend

from src.core.config import settings

# Inicializa o broker RabbitMQ
broker = AioPikaBroker(
    settings.RABBITMQ_URL,
)

# Inicializa o Redis Result Backend
result_backend = RedisAsyncResultBackend(
    settings.REDIS_URL,
)

# Configura o broker para usar o result backend
broker.with_result_backend(result_backend)

# Decorator exportado para registrar tasks
task = broker.task
