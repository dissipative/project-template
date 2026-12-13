PYTHON ?= python3
.PHONY: check lint test coverage
check: lint test
lint:
	$(PYTHON) -m ruff check .
	$(PYTHON) -m ruff format --check .
test:
	PYTHONPATH=src $(PYTHON) -m pytest --cov=src --cov-report=term-missing
coverage: test
