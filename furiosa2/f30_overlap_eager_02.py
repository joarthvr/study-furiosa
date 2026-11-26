"""
furiosa-llm serve furiosa-ai/Qwen3-8B-FP8 --device npu:7 --host 127.0.0.1 --port 8000
"""

# ? --enable-overlap-scheduling은 Furiosa-LLM
# ? 서빙 엔진에서 CPU 스케쥴링 작업과 NPU의 추론 연산을 겹쳐 실행하도록 하는 최적화 옵션
# ? Continuous Batching: 여러 사용자의 요청을 동적으로 묶어 NPU에서 처리하는 기술
# ? Overlap Schedling: NPU가 현재 배치를 처리하는 동안 CPU가 다음 배치를 준비하는 기술
# ? <-> Eager Schediling 순차 처리에 유리, 디폴트.

import statistics
import time
from concurrent.futures import ThreadPoolExecutor

from common import get_llm

llm = get_llm(max_tokens=1000)

prompts = [f"NPU 추론 최적화 방법 {i}번을 설명해줘." for i in range(16)]
start = time.perf_counter()
total_tokens = 0

for prompt in prompts:
    res = llm.invoke(prompt)

    usage = res.usage_metadata or {}
    tokens = usage.get("output_tokens", 0)

    total_tokens = tokens + total_tokens

elapsed = time.perf_counter() - start

print("전체 요청: ", len(prompts))
print("전체 출력 토큰: ", total_tokens)
print("전체 소요시간: ", round(elapsed, 3), "초")
print("RPS: ", round(len(prompts) / elapsed, 3))
print("TPS: ", round(total_tokens / elapsed, 3))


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
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(ask, prompts))
    total_time = time.perf_counter() - start

    latencies = [r[0] for r in results]
    total_tokens = sum(r[1] for r in results)

    print(f"---- Workers: {workers}")

    print("전체 토큰:", total_tokens)
    print("전체 시간:", round(total_time, 3), "초")
    print("평균 지연:", round(statistics.mean(latencies), 2), "초")
    print("RPS:", round(len(results) / total_time, 2), "req/s")
    print("Output TPS:", round(total_tokens / total_time, 2), "token/s")

# ? ------------ eager 모드 --------------------
"""
전체 요청:  16
전체 출력 토큰:  16000
전체 소요시간:  157.257 초
RPS:  0.102
TPS:  101.744
---- Workers: 1
전체 토큰: 16000
전체 시간: 157.546 초
평균 지연: 9.85 초
RPS: 0.1 req/s
Output TPS: 101.56 token/s
---- Workers: 2
전체 토큰: 16000
전체 시간: 83.003 초
평균 지연: 10.37 초
RPS: 0.19 req/s
Output TPS: 192.76 token/s
        ---- Workers: 4
전체 토큰: 16000
전체 시간: 42.364 초
평균 지연: 10.59 초
RPS: 0.38 req/s
Output TPS: 377.68 token/s
---- Workers: 8
전체 토큰: 16000
전체 시간: 22.537 초
평균 지연: 11.26 초
RPS: 0.71 req/s
Output TPS: 709.94 token/s
"""

# ? ------------ overlap 모드 --------------------
"""
전체 요청:  16
전체 출력 토큰:  16000
전체 소요시간:  155.519 초
RPS:  0.103
TPS:  102.881
---- Workers: 1
전체 토큰: 16000
전체 시간: 155.729 초
평균 지연: 9.73 초
RPS: 0.1 req/s
Output TPS: 102.74 token/s
---- Workers: 2
전체 토큰: 16000
전체 시간: 82.349 초
평균 지연: 10.29 초
RPS: 0.19 req/s
Output TPS: 194.29 token/s
---- Workers: 4
전체 토큰: 16000
전체 시간: 41.9 초
평균 지연: 10.47 초
RPS: 0.38 req/s
Output TPS: 381.87 token/s
---- Workers: 8
전체 토큰: 16000
전체 시간: 22.326 초
평균 지연: 11.16 초
RPS: 0.72 req/s
Output TPS: 716.67 token/s
"""
