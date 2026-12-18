.PHONY: test

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/

lint:
	flake8 src tests

format:
	black src tests

build:
	python setup.py build
