# DevOps, CI/CD & Monitoring Lab

A hands-on starter repository for learning the flow:

**GitHub → Build → Test → Docker → Deploy → Monitor**

This project contains a small Flask API so the operational workflow stays visible and easy to experiment with.

## What you will learn

- DevOps culture, branching, pull requests, and protected `main` workflows.
- Automated linting and unit tests in GitHub Actions.
- Reproducible Docker builds and local environment management.
- Deployment patterns using Docker Compose and Kubernetes manifests.
- Basic health checks, application metrics, and container logs.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
make install
make test
make lint
make run
```

Then open `http://localhost:8080/health`, `http://localhost:8080/api/greeting?name=Dhanusha`, or `http://localhost:8080/metrics`.

## Run with Docker

```bash
docker compose up --build
curl http://localhost:8080/health
docker compose logs -f api
```

Stop it with `docker compose down`.

## Repository map

```text
app/                         Flask service and endpoints
tests/                       Automated tests
.github/workflows/ci.yml     PR/push lint, test, and Docker build
.github/workflows/deploy.yml Manual SSH deployment workflow
docker-compose.yml           Local development environment
docker-compose.prod.yml      Production image deployment example
deploy/k8s/                  Kubernetes Deployment and Service
docs/learning-path.md        Guided exercises and next steps
```

## Suggested exercises

1. Create a branch and change the greeting response.
2. Add a test, open a pull request, and inspect the CI run.
3. Build and run the container locally.
4. Add a structured JSON log line and inspect it with `docker compose logs`.
5. Add Prometheus and Grafana, then create an alert for `/health` failures.
6. Configure GitHub environment approvals and run the manual deployment workflow.

See [`docs/learning-path.md`](docs/learning-path.md) for the full learning path and deployment secrets.
