import statistics
import time
from concurrent.futures import ThreadPoolExecutor

from common import run_once

prompts = [f"NPU 추론 최적화 방법 {i}번을 자세히 알려줘." for i in range(8)]


def ask(prompt):
    return run_once(prompt, 100)


for workers in [1, 2, 4, 8]:
    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(
            pool.map(
                lambda prompts: run_once(prompts, 50),
                prompts,
            )
        )

    elapsed = time.perf_counter() - start
    total_tokens = sum(r["output_tokens"] for r in results)

    avg_latency = statistics.mean(r["elapsed"] for r in results)

    print(
        f"workers={workers} requests={len(results)} elapsed={elapsed:.2f}s "
        f"tokens={total_tokens} tps={total_tokens / elapsed:.1f}"
        f"avg_latency={avg_latency:.1f}"
    )
