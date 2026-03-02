from flask import Flask
import time
import threading
import logging
import psutil
from prometheus_client import start_http_server, Gauge

app = Flask(__name__)

cpu_usage_gauge = Gauge('app_cpu_usage_percent', 'CPU usage percent')
memory_usage_gauge = Gauge('app_memory_usage_mb', 'Memory usage in MB')

logging.basicConfig(level=logging.INFO)

def generate_load():
    while True:
        # Simulate CPU work
        sum(i*i for i in range(1000000))

        # Capture metrics
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.Process().memory_info().rss / (1024 * 1024)

        cpu_usage_gauge.set(cpu)
        memory_usage_gauge.set(memory)

        logging.info(f"CPU: {cpu}% | Memory: {memory} MB")
        time.sleep(2)

@app.route("/")
def home():
    return "Generator running"

if __name__ == "__main__":
    start_http_server(8001)  # Prometheus metrics endpoint
    thread = threading.Thread(target=generate_load)
    thread.start()
    app.run(host="0.0.0.0", port=5000)