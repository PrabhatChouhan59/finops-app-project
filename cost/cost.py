from fastapi import FastAPI
import requests

app = FastAPI()

PROMETHEUS_URL = "http://prometheus:9090"

CPU_PRICE = 0.02
MEM_PRICE = 0.01

def query_prometheus(query):
    response = requests.get(
        f"{PROMETHEUS_URL}/api/v1/query",
        params={"query": query}
    )
    return response.json()

@app.get("/cost-report")
def cost_report():
    cpu_data = query_prometheus("app_cpu_usage_percent")
    mem_data = query_prometheus("app_memory_usage_mb")

    cpu_value = float(cpu_data["data"]["result"][0]["value"][1]) if cpu_data["data"]["result"] else 0
    mem_value = float(mem_data["data"]["result"][0]["value"][1]) if mem_data["data"]["result"] else 0

    cpu_cost = cpu_value * CPU_PRICE
    mem_cost = (mem_value / 1024) * MEM_PRICE

    return {
        "cpu_usage_percent": cpu_value,
        "memory_mb": mem_value,
        "estimated_cpu_cost": cpu_cost,
        "estimated_memory_cost": mem_cost,
        "total_estimated_cost": cpu_cost + mem_cost
    }