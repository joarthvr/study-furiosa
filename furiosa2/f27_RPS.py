# RPS : Request Per Seconds

import time
from concurrent.futures import ThreadPoolExecutor

from common import get_llm

llm = get_llm(max_tokens=100)

prompts = [f"NPU 추론 최적화 방법 {i} 번을 설명해줘" for i in range(16)]


def ask(prompt):
    res = llm.invoke(prompt)
    usage = res.usage_metadata or {}
    return usage.get("output_tokens", 0)


start = time.perf_counter()

with ThreadPoolExecutor(max_workers=4) as executer:
    tokens = list(executer.map(ask, prompts))

elapsed = time.perf_counter() - start

total_tokens = sum(tokens)


print("전체 출력 토큰:", total_tokens)
print("전체 시간:", round(elapsed, 2), "초")
print("Output TPS: ", round(total_tokens / elapsed, 2), "token/s")
print("RPS", round(len(prompts) / elapsed, 2))

"""
전체 출력 토큰: 1600
전체 시간: 4.35 초
Output TPS:  367.43 token/s
RPS 3.67
"""
