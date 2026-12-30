PYTHON ?= python

.PHONY: install test lint format typecheck validate quality

install:
	$(PYTHON) -m pip install -e ".[dev]"

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .

typecheck:
	$(PYTHON) -m mypy src

validate:
	$(PYTHON) tools/validate_lectures.py
	$(PYTHON) tools/validate_notebooks.py
	$(PYTHON) tools/validate_latex.py
	$(PYTHON) tools/verify_worked_examples.py

quality: lint typecheck test validate
