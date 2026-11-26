import time
import urllib.request

from langchain_openai import ChatOpenAI
from pydantic import SecretStr

BASE_URL = "http://127.0.0.1:8000/v1"
INPUT = "NPU와 GPU의 차이점을 설명해줘"


def get_llm(max_tokens=1000, temperature=0, top_p=0.9):
    llm = ChatOpenAI(
        base_url=BASE_URL,
        api_key=SecretStr("EMPTY"),
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=top_p,
    )
    return llm


def run_once(prompt, max_tokens=1000):
    llm = get_llm(max_tokens)

    start = time.perf_counter()
    res = llm.invoke(prompt)
    elapsed = time.perf_counter() - start

    usage = res.usage_metadata or {}

    return {
        "elapsed": round(elapsed, 2),  # ttfc
        "input_tokens": usage.get("input_tokens", 0),
        "output_tokens": usage.get("output_tokens", 0),
        "text": res.content,
    }


METRICS_URL = "http://127.0.0.1:8000/metrics"


def print_metrics(queries, hits, hit_rate, kv_usage):
    print("------------- Furiosa NPU Cache 상태 --------------")
    print(f"Prefix Cache 조회 횟수: {queries:.0f}")
    print(f"Prefix Cache 적중 횟수: {hits:.0f}")
    print(f"Prefix Cache 적중률: {hit_rate:.1%}")
    print(f"KV Cache 사용률: {kv_usage:.1%}")


def get_cache_metrics(is_print=False):
    with urllib.request.urlopen(METRICS_URL, timeout=5) as res:
        data = res.read().decode("utf-8")

    hits = 0.0
    queries = 0.0
    kv_usage = 0.0

    for line in data.splitlines():
        if line.startswith("#"):
            continue
        if line.startswith("furiosa_llm_prefix_cache_hits{"):
            hits += float(line.split()[-1])
        elif line.startswith("furiosa_llm_prefix_cache_queries{"):
            queries += float(line.split()[-1])
        elif line.startswith("furiosa_llm_kv_cache_usage_percent{"):
            kv_usage = max(kv_usage, float(line.split()[-1]))

    hit_rate = hits / queries if queries else 0.0

    if is_print:
        print_metrics(queries, hits, hit_rate, kv_usage)

    return {
        "hits": hits,
        "queries": queries,
        "hit_rate": hit_rate,
        "kv_usage": kv_usage,
    }
