.PHONY: setup check lint test micropython emulator site serve run

# Uses .venv/ if `make setup` has created it, otherwise the system Python.
VENV_PYTHON := $(CURDIR)/.venv/bin/python
PYTHON ?= $(if $(wildcard $(VENV_PYTHON)),$(VENV_PYTHON),python3)

setup:  ## Create .venv, install dependencies and the git hook
	python3 -m venv .venv
	$(VENV_PYTHON) -m pip install -r requirements-dev.txt -r requirements-docs.txt
	$(VENV_PYTHON) -m pre_commit install

check: lint test micropython  ## Everything CI runs, except the site build

lint:  ## pre-commit hooks on all files
	$(PYTHON) -m pre_commit run --all-files

test:  ## Desktop smoke test; screens are saved in smoke-output/
	CASIOPLOT_HEADLESS=1 $(PYTHON) tools/smoke_test.py

micropython:  ## Run programs under MicroPython 1.9.4 (first run builds it)
	sh tools/build_micropython.sh
	$(PYTHON) tools/micropython_test.py

emulator:  ## Optional: run in a separate fx-CG100 emulator (docs/development.md)
	$(PYTHON) tools/emulator_test.py

site:  ## Build the documentation site into site/
	$(PYTHON) tools/build_site.py

serve:  ## Preview the documentation site
	$(PYTHON) tools/build_site.py --serve

run:  ## Run one program in a window: make run PROGRAM=mandelbrot
	PYTHONPATH=tools $(PYTHON) programs/$(PROGRAM)/$(PROGRAM).py
