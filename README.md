# Flask App Monitoring Stack

A production-style observability stack built with Python, Prometheus, and Grafana, containerized using Docker Compose.

## Stack
- **Python/Flask** — instrumented API with custom Prometheus metrics
- **Prometheus** — metrics scraping and storage
- **Grafana** — real-time dashboard visualization
- **Docker Compose** — container orchestration

## Features
- Custom metrics: request rate, latency histograms, error rate tracking
- Three monitored endpoints: `/`, `/api/orders`, `/api/users`
- Grafana dashboard with time series and stat panels
- Deployed locally and on AWS EC2

## Run Locally
```bash
docker compose up --build
```
- Flask app: http://localhost:5000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin123)

## Architecture
Flask App → exposes /metrics → Prometheus scrapes every 15s → Grafana visualizes
