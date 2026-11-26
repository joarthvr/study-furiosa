import requests

url = "http://127.0.0.1:80000/metrics"

res = requests.get(url, timeout=5)
res.raise_for_status()


keywords = [
    "num_requests_running",
    "num_requests_waiting",
    "kv_cache_usage_percent",
    "e2e_request_latency_seconds",
]

for line in res.text.splitlines():
    if line.startswith("#"):
        continue
    if any(word in line for word in keywords):
        print(line)
