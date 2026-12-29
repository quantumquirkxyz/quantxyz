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
	$(PYTHON) tools/validate_notebooks.py --allow-unexecuted
	$(PYTHON) tools/validate_latex.py

quality: lint typecheck test
