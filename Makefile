.PHONY: update-pip setup test lint build-docker

update-pip:
	python3 -m pip install --upgrade pip

setup:
	python3 -m pip install -r test-requirements.txt
	python3 -m pip install "ruff==0.1.15"

test:
	PYTHONPATH=. python3 -m pytest -vv --cov=python_hosts --cov-report=term-missing --cov-report=xml --junitxml=pytest.xml

lint:
	ruff check --select=E9,F63,F7,F82 --target-version=py310 python_hosts tests setup.py
	ruff check --target-version=py310 python_hosts tests setup.py

build-docker:
	docker buildx build -f Dockerfile . -t python-hosts

.DEFAULT_GOAL := test
