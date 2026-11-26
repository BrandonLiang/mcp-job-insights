.PHONY: help venv setup resolve requirements update install installation unit integration test e2e instructions

help: ## List available project commands
	@awk '/^[a-zA-Z0-9_-]+:.*## / { target=$$1; sub(/:.*/, "", target); description=$$0; sub(/^.*## /, "", description); printf "%-16s %s\n", target, description }' targets.mk

venv: ## Create a Python 3.12 virtual environment
	@$(PYTHON) -c 'import sys; assert sys.version_info[:2] == (3, 12), "Use Python 3.12"'
	@$(PYTHON) -m venv $(VENV)

setup: install ## Create the virtual environment and install project dependencies

resolve: ## Resolve dependencies from pyproject.toml and write uv.lock and requirements.txt
	$(UV) lock --python $(PYTHON)
	$(UV) export --format requirements.txt --output-file requirements.txt

requirements: ## Export the current lockfile to requirements.txt
	$(UV) export --format requirements.txt --output-file requirements.txt

update: ## Upgrade allowed dependencies, refresh requirements.txt, and sync the environment
	$(UV) lock --upgrade --python $(PYTHON)
	$(UV) export --format requirements.txt --output-file requirements.txt
	$(UV) sync --python $(PYTHON)

install: venv ## Install the project and development dependencies into the Python 3.12 environment
	$(UV) sync --python $(PYTHON)

installation: install ## Alias for install

unit: ## Run offline unit tests for the Python library API
	$(VENV)/bin/python -m pytest -m unit

integration: ## Verify MCP stdio startup, tool registration, and local tool calls
	$(VENV)/bin/python -m pytest -m integration

test: unit integration ## Run unit and integration tests (no live Blind requests)

e2e: ## Run live end-to-end checks against public Blind pages
	$(VENV)/bin/python test_client.py

instructions: ## Print the project README and usage instructions
	cat README.md
