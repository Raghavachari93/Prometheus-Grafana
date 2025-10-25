from flask import Flask, jsonify, Response
from prometheus_client import Counter, Summary, generate_latest, CONTENT_TYPE_LATEST
import time, random

app = Flask(__name__)

REQUESTS = Counter('demo_requests_total', 'Total demo requests', ['endpoint'])
LATENCY = Summary('demo_request_latency_seconds', 'Request latency in seconds')

@app.route("/")
def home():
    return jsonify(message="Hello — Prometheus demo!")

@app.route("/work")
@LATENCY.time()
def work():
    # simulate variable work
    ms = random.randint(50, 300)
    time.sleep(ms / 1000.0)
    REQUESTS.labels(endpoint="/work").inc()
    return jsonify(status="done", slept_ms=ms)

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

