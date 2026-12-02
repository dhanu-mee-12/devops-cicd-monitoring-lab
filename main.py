import os
import time
from flask import Flask, jsonify, request

START_TIME = time.time()
REQUEST_COUNT = 0


def create_app():
    app = Flask(__name__)
    version = os.getenv("APP_VERSION", "dev")

    @app.before_request
    def count_request():
        global REQUEST_COUNT
        REQUEST_COUNT += 1

    @app.get("/")
    def root():
        return jsonify({"service": "devops-cicd-monitoring-lab", "version": version})

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "uptime_seconds": round(time.time() - START_TIME, 2)})

    @app.get("/api/greeting")
    def greeting():
        name = request.args.get("name", "DevOps learner").strip() or "DevOps learner"
        return jsonify({"message": f"Hello, {name}!", "version": version})

    @app.get("/metrics")
    def metrics():
        body = (
            "# HELP app_requests_total Total HTTP requests received.\n"
            "# TYPE app_requests_total counter\n"
            f"app_requests_total {REQUEST_COUNT}\n"
            "# HELP app_uptime_seconds Application uptime in seconds.\n"
            "# TYPE app_uptime_seconds gauge\n"
            f"app_uptime_seconds {time.time() - START_TIME:.2f}\n"
        )
        return app.response_class(body, mimetype="text/plain")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
