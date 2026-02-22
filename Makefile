.PHONY: help install start stop restart logs shell test lint format clean test-coverage

# Variables
DOCKER_COMPOSE = docker compose
DOCKER_COMPOSE_TEST = docker compose -f docker-compose.test.yml

help: ## Show this help message
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies using uv (creates venv and syncs deps)
	uv sync --all-extras --dev

start: ## Start all services (API, Worker, DB, Brokers, Monitoring)
	$(DOCKER_COMPOSE) up -d --build

stop: ## Stop all services
	$(DOCKER_COMPOSE) down

restart: stop start ## Restart all services

logs: ## Tail logs for all services
	$(DOCKER_COMPOSE) logs -f

logs-api: ## Tail logs for the API service
	$(DOCKER_COMPOSE) logs -f api

logs-worker: ## Tail logs for the Worker service
	$(DOCKER_COMPOSE) logs -f worker

shell: ## Open a shell inside the API container
	$(DOCKER_COMPOSE) exec api /bin/bash

# Testing and Linting
test: ## Run unit and integration tests
	uv run pytest tests/ -v

test-coverage: ## Run tests and generate coverage report
	uv run pytest tests/ --cov=src --cov-report=term-missing --cov-report=html

lint: ## Run Ruff linter and type checker (mypy)
	uv run ruff check .
	uv run mypy src/

format: ## Format code using Ruff
	uv run ruff check --fix .
	uv run ruff format .

clean: ## Clean up cache, pycache, and coverage files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	rm -rf htmlcov/ .coverage
	$(DOCKER_COMPOSE) down -v
	$(DOCKER_COMPOSE_TEST) down -v
