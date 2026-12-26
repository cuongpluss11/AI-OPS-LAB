.DEFAULT_GOAL := help
.PHONY: help setup lint format test train serve eval check
ML := labs/ml-platform
LLM := labs/llm-assistant

help: ## Liệt kê các lệnh
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-8s %s\n", $$1, $$2}'

setup: ## Cài dependency cho cả hai lab
	cd $(ML) && uv sync --locked
	cd $(LLM) && uv sync --locked

lint: ## Kiểm tra lỗi và format
	cd $(ML) && uv run ruff check . && uv run ruff format --check .
	cd $(LLM) && uv run ruff check . && uv run ruff format --check .

format: ## Tự sửa format
	cd $(ML) && uv run ruff check --fix . && uv run ruff format .
	cd $(LLM) && uv run ruff check --fix . && uv run ruff format .

test: ## Chạy test
	cd $(ML) && uv run pytest
	cd $(LLM) && uv run pytest

train: ## Tải dữ liệu và train model dự báo nhu cầu taxi
	cd $(ML) && uv run python -m demand.train

serve: ## Chạy API dự đoán ở http://localhost:8000/docs
	cd $(ML) && uv run uvicorn demand.api:app --reload

eval: ## Chấm điểm retrieval trên golden set
	cd $(LLM) && uv run python -m assistant.evaluate

check: lint test eval ## Chạy mọi thứ CI chạy
