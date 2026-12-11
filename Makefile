.PHONY: install format lint test clean build all

all: install format test build

install:
	uv sync --all-groups

format:
	uv run ruff format .
	uv run ruff check --fix .

lint:
	uv run ruff format --check .
	uv run ruff check .

test:
	cd lecture6_testing/portfolio-analytics && uv run pytest -m "not slow"

clean:
	rm -rf .venv .ruff_cache .pytest_cache dist
	find . -type d -name "__pycache__" -exec rm -rf {} +

build:
	cd lecture6_testing/portfolio-analytics && uv build
