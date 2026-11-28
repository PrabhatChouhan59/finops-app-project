

A Kubernetes-based FinOps simulation platform that monitors CPU and memory consumption of containerized applications and calculates estimated infrastructure cost using Prometheus metrics.

Flow:

Generator Pods
→ Expose /metrics
→ Prometheus scrapes metrics
→ Cost Engine queries Prometheus API
→ Cost report generated

🧰 Tech Stack

Backend Services	Python (Flask, FastAPI)
Metrics	Prometheus
Containerization	Docker
Orchestration	Kubernetes (KIND)
Monitoring	Prometheus
OS	Ubuntu 24.04

'''
📁 Project Structure
finops/
│
├── services/
│   └── generator/
│       ├── app.py
│       ├── requirements.txt
│       └── Dockerfile
│
├── cost-engine/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s/
│   ├── namespace.yaml
│   ├── generator-deployment.yaml
│   ├── cost-engine-deployment.yaml
│   └── prometheus.yaml
│
└── README.md
'''
⚙️ Prerequisites

Ensure the following tools are installed:

Docker

KIND

kubectl

Python 3.11+

Verify installation:

docker --version
kind --version
kubectl version --client
🛠 Setup & Deployment Guide

Step 1 — Create KIND Cluster
kind create cluster --name finops

Step 2 — Build Docker Images

From project root:

docker build -t generator:latest ./services/generator
docker build -t cost-engine:latest ./cost-engine

Step 3 — Load Images into KIND
kind load docker-image generator:latest --name finops-app
kind load docker-image cost-engine:latest --name finops-app

Step 4 — Deploy to Kubernetes
kubectl apply -f manifests/

Verify pods:

kubectl get pods -n finops-app

Step 5 — Access Cost Engine API

Port forward:

kubectl port-forward svc/cost-engine 8000:8000 -n finops-app

Open in browser:

http://localhost:8000/cost-report

📊 Cost Calculation Logic

The Cost Engine calculates estimated cost using a simple pricing model:

CPU price: $0.02 per usage unit

Memory price: $0.01 per GB

Formula:

cpu_cost = cpu_usage * CPU_PRICE
memory_cost = (memory_mb / 1024) * MEMORY_PRICE
total_cost = cpu_cost + memory_cost

This simulates how cloud providers charge based on resource consumption.

🔍 Monitoring Details

Prometheus scrapes metrics from:

generator:8001

Custom metrics exposed:

app_cpu_usage_percent

app_memory_usage_mb

You can port-forward Prometheus if needed:

kubectl port-forward svc/prometheus 9090:9090 -n finops-app

Access:

http://localhost:9090

🛑 How to Delete the Cluster
kind delete cluster --name finops-app
