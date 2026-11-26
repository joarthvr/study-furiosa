# 동시요청수별 성능 비교

import statistics
import time
from concurrent.futures import ThreadPoolExecutor

from common import get_llm

llm = get_llm(max_tokens=100)

prompts = [f"NPU 추론 최적화 방법 {i} 번을 설명해줘" for i in range(16)]


def ask(prompt):
    start = time.perf_counter()
    res = llm.invoke(prompt)
    elapsed = time.perf_counter() - start
    usage = res.usage_metadata or {}
    tokens = usage.get("output_tokens", 0)
    return elapsed, tokens


for workers in [1, 2, 4, 8]:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executer:
        results = list(executer.map(ask, prompts))
    total_time = time.perf_counter() - start

    latencies = [r[0] for r in results]
    total_tokens = sum(r[1] for r in results)

    print(f"---- Workers: {workers}")

    print("전체 시간", total_tokens)
    print("평균 지연:", round(statistics.mean(latencies), 2), "초")
    print("요청 처리량: ", round(len(results) / total_time, 2), "token/s")
    print("Output TPS", round(total_tokens / total_time), 2)

"""

"""
