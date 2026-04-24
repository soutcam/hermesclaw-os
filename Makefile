.PHONY: install dev test lint

install:
	pnpm install

lint:
	@echo "Add frontend/backend linters here"

test:
	pytest -q

dev:
	@echo "Run app-specific dev commands"
