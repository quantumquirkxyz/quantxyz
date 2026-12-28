PYTHON ?= python

.PHONY: install test lint format typecheck quality

install:
	$(PYTHON) -m pip install -e ".[dev]"

test:
	$(PYTHON) -m pytest

lint:
	ruff check .

format:
	ruff format .

typecheck:
	mypy src

quality: lint typecheck test
