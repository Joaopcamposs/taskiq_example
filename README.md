# TaskIQ Study Project

Este é um projeto de estudos completo e moderno projetado para demonstrar a integração de várias tecnologias em uma arquitetura limpa (Clean Architecture / Domain-Driven Design - DDD). O código está 100% assíncrono e possui cobertura de testes de 100%.

## 🚀 Tecnologias Utilizadas

- **Web Framework:** [FastAPI](https://fastapi.tiangolo.com/) (100% assíncrono)
- **Task Queue & Message Broker:** [TaskIQ](https://taskiq-python.github.io/) com:
  - RabbitMQ (Broker principal via `aio-pika`)
  - Redis (Result Backend)
  - Kafka (Configurado na infraestrutura do Docker)
- **Banco de Dados:** PostgreSQL com [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (Async) e [Alembic](https://alembic.sqlalchemy.org/) para migrações
- **Monitoramento:** Prometheus e Grafana
- **Arquitetura:** Domain-Driven Design (DDD)
- **Gerenciamento de Dependências:** [uv](https://github.com/astral-sh/uv)
- **Ferramentas de Qualidade de Código:** Ruff (Linter/Formatter) e Mypy (Type checking)
- **Testes:** Pytest com cobertura 100%

## 📂 Estrutura do Projeto

O projeto segue os princípios de Domain-Driven Design (DDD), separando as responsabilidades em camadas:

```
src/
├── core/                   # Configurações globais e exceções base
├── domain/                 # Entidades e interfaces de repositórios (Sem dependências externas)
│   ├── entities/
│   └── repositories/
├── application/            # Casos de uso e definições das tarefas em background (TaskIQ)
│   ├── use_cases/
│   └── tasks/
├── infrastructure/         # Implementações de banco de dados, brokers de mensageria e integrações
│   ├── database/
│   │   ├── models/         # Modelos SQLAlchemy
│   │   └── repositories/   # Implementações reais dos repositórios
│   └── messaging/          # Configurações do RabbitMQ, Redis, e TaskIQ
└── presentation/           # Interfaces de entrada (API REST com FastAPI)
    └── api/
        ├── routes/         # Endpoints da API
        ├── dependencies.py # Injeção de dependências do FastAPI
        └── main.py         # Ponto de entrada do FastAPI
```

## 🛠️ Como Executar o Projeto

O projeto foi containerizado para facilitar a execução local.

### Pré-requisitos
- Docker
- Docker Compose
- Make (Opcional, mas recomendado)

### Subindo a Infraestrutura (API + Worker + Bancos)

Utilize o `Makefile` para facilitar a execução de comandos.

1. **Subir os containers:**
   ```bash
   make start
   ```
   Isso irá iniciar o PostgreSQL, Redis, RabbitMQ, Zookeeper, Kafka, Prometheus, Grafana, a API FastAPI e o Worker do TaskIQ.

2. **Verificar os logs:**
   ```bash
   make logs
   ```
   Para ver logs específicos: `make logs-api` ou `make logs-worker`

3. **Parar a infraestrutura:**
   ```bash
   make stop
   ```

### 📡 Serviços e Portas

- **FastAPI (API REST e Swagger UI):** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Prometheus:** [http://localhost:9090](http://localhost:9090)
- **Grafana:** [http://localhost:3000](http://localhost:3000) *(User: admin, Password: admin)*
- **RabbitMQ Management UI:** [http://localhost:15672](http://localhost:15672) *(User: guest, Password: guest)*
- **PostgreSQL:** `localhost:5432`
- **Redis:** `localhost:6379`
- **Kafka:** `localhost:9092`

## 🧪 Testes e Qualidade de Código

O projeto possui 100% de cobertura de testes unitários e de integração, utilizando bancos em memória (SQLite Async) e mocking para a camada de mensageria.

### Executar os testes
Para rodar os testes localmente, é necessário ter o Python 3.11+ e o [uv](https://github.com/astral-sh/uv) instalado (`pip install uv`).

1. **Instalar dependências:**
   ```bash
   make install
   ```

2. **Rodar os testes e gerar relatório de cobertura:**
   ```bash
   make test-coverage
   ```

### Executar Linter e Formatação
O código segue padrões rigorosos mantidos pelo `Ruff` e `Mypy`.

- **Verificar erros (Lint/Type Check):**
   ```bash
   make lint
   ```

- **Formatar código automaticamente:**
   ```bash
   make format
   ```

## 📌 Como funciona o fluxo de processamento (TaskIQ)

1. Um cliente faz uma requisição POST para `/processes/` com um payload contendo o nome do processo.
2. A API (Presentation Layer) recebe a requisição, e passa para o `ProcessManagerUseCase` (Application Layer).
3. O Use Case salva a entidade no PostgreSQL com status `PENDING` via `ProcessRepository` (Infrastructure Layer).
4. O Use Case enfileira a tarefa no RabbitMQ usando o decorador do TaskIQ (`process_task.kiq()`).
5. A API retorna o ID do processo imediatamente para o cliente.
6. O Worker do TaskIQ, que está escutando o RabbitMQ, consome a mensagem.
7. O Worker executa a tarefa `process_task` de forma assíncrona, atualiza o status no banco para `PROCESSING`, simula uma operação pesada (`asyncio.sleep`) e finaliza alterando o status para `COMPLETED`.
8. O cliente pode consultar o status do processo via GET `/processes/{id}`.
