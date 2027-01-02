PYTHON ?= python
UV ?= uv

.PHONY: install test test-collection lint format format-check typecheck validate quality benchmark

install:
	$(UV) sync --locked --extra dev

test:
	$(PYTHON) -m pytest
	@for project in projects/*; do \
		if [ -d "$$project/tests" ]; then (cd "$$project" && PYTHONPATH=src $(PYTHON) -m pytest tests); fi; \
	done

test-collection:
	$(PYTHON) -m pytest --collect-only -q tests src
	@for project in projects/*; do \
		if [ -d "$$project/tests" ]; then (cd "$$project" && PYTHONPATH=src $(PYTHON) -m pytest --collect-only -q tests); fi; \
	done

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .

format-check:
	$(PYTHON) -m ruff format --check .

typecheck:
	$(PYTHON) -m mypy src

validate:
	$(PYTHON) tools/validate_lectures.py
	$(PYTHON) tools/validate_notebooks.py
	$(PYTHON) tools/validate_latex.py
	$(PYTHON) tools/verify_worked_examples.py
	$(PYTHON) scripts/validate_governance.py

quality: lint format-check typecheck test validate

benchmark:
	$(PYTHON) scripts/benchmark_backtesting.py --events 1000 --orders 100 --commit-sha "$(shell git rev-parse HEAD 2>/dev/null || echo unknown)"
