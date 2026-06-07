from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter(
    'app_requests_total',
    'Total request count',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'app_request_latency_seconds',
    'Request latency in seconds',
    ['endpoint']
)

@app.route('/')
def home():
    start = time.time()
    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(time.time() - start)
    return jsonify({"message": "Monitoring stack is live", "status": "healthy"})

@app.route('/api/orders')
def orders():
    start = time.time()
    time.sleep(random.uniform(0.1, 0.5))  # Simulates real latency
    status = random.choice(['200', '200', '200', '500'])  # Occasional errors
    REQUEST_COUNT.labels(method='GET', endpoint='/api/orders', status=status).inc()
    REQUEST_LATENCY.labels(endpoint='/api/orders').observe(time.time() - start)
    return jsonify({"orders": random.randint(10, 500), "status": status})

@app.route('/api/users')
def users():
    start = time.time()
    time.sleep(random.uniform(0.05, 0.3))
    REQUEST_COUNT.labels(method='GET', endpoint='/api/users', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/users').observe(time.time() - start)
    return jsonify({"active_users": random.randint(100, 1000)})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
