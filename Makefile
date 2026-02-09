.PHONY: install dev install-dev test lint format clean build publish

install:
	pip install -e .

dev:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -e .

install-dev:
	pip install -e ".[dev]"

test:
	python -m pytest tests/ -v

lint:
	flake8 src/devdash
	mypy src/devdash

format:
	black src/devdash
	isort src/devdash

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .mypy_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

publish: build
	python -m twine upload dist/*

run:
	devdash

watch:
	devdash --watch
