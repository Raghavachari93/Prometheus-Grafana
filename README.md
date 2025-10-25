# Project 39 — Monitoring with Prometheus & Grafana

Local demo: Prometheus + Grafana monitoring a small instrumented Flask app.

## What’s included
- demo-app: Flask app instrumented with `prometheus_client` (/metrics)
- Prometheus: scrapes demo-app and node-exporter
- Grafana: pre-provisioned data source + demo dashboard
- Docker Compose to run the whole stack

## Quick start (Docker Compose)
1. Clone repo:
   ```bash
   git clone https://github.com/Raghavachari93/Prometheus-Grafana.git
   cd Prometheus-Grafana

