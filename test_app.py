from app.main import create_app


def client():
    return create_app().test_client()


def test_root_returns_service_metadata():
    response = client().get("/")
    assert response.status_code == 200
    assert response.json["service"] == "devops-cicd-monitoring-lab"


def test_health_check_is_available():
    response = client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_greeting_accepts_a_name():
    response = client().get("/api/greeting?name=Dhanusha")
    assert response.json["message"] == "Hello, Dhanusha!"


def test_metrics_exposes_request_counter():
    response = client().get("/metrics")
    assert response.status_code == 200
    assert "app_requests_total" in response.text
