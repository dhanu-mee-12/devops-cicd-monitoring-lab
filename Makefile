.PHONY: install test lint run build up down
install:
	python -m pip install -r requirements-dev.txt
test:
	pytest -q
lint:
	ruff check .
run:
	flask --app app.main run --host 0.0.0.0 --port 8080
build:
	docker build -t devops-cicd-monitoring-lab:local .
up:
	docker compose up --build -d
down:
	docker compose down
