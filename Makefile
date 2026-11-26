PYTHON ?= python3.12
UV ?= uv
VENV ?= .venv

.DEFAULT_GOAL := help

include targets.mk
