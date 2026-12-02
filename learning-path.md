# Learning path

## 1. DevOps culture and Git/GitHub

- Create a feature branch for each change.
- Open a pull request and require the CI check before merging.
- Keep commits small and explain the operational impact in the PR description.
- Use `main` as the releasable branch.

## 2. CI/CD pipeline

The pipeline in `.github/workflows/ci.yml` runs on pushes and pull requests:

1. Checkout source.
2. Install Python dependencies with pip caching.
3. Run Ruff linting.
4. Run pytest.
5. Build the Docker image only after tests pass.

The manual `deploy.yml` workflow demonstrates a production deployment over SSH. It expects `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY`, and `GHCR_READ_TOKEN` repository/environment secrets.

## 3. Docker and environments

- Local development: `docker compose up --build`.
- Production example: `docker-compose.prod.yml` pulls a tagged image.
- Kubernetes example: `kubectl apply -f deploy/k8s/`.
- Keep configuration in environment variables, never in source control.

## 4. Monitoring and observability

- Liveness/readiness: `GET /health`.
- Basic application metric: `GET /metrics`.
- Container logs: `docker compose logs -f api`.
- Kubernetes logs: `kubectl logs -f deploy/devops-cicd-monitoring-lab`.

A next step is to connect `/metrics` to Prometheus and add Grafana dashboards, alerting on health-check failures and request volume.
