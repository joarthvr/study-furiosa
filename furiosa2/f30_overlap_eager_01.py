"""
furiosa-llm serve furiosa-ai/Qwen3-8B-FP8 --device npu:7 --host 127.0.0.1 --port 8000
"""

import time

from common import get_llm

llm = get_llm(max_tokens=100)


prompts = [f"NPU 추론 최적화 방법 {i}번을 설명해줘." for i in range(8)]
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

# ? ------------ eager 모드 --------------------

"""
전체 요청:  8
전체 출력 토큰:  800
전체 소요시간:  7.833 초
RPS:  1.021
TPS:  102.138
"""

# ? ------------ overlap 모드 --------------------
"""
전체 요청:  8
전체 출력 토큰:  800
전체 소요시간:  7.885 초
RPS:  1.015
TPS:  101.46
"""
