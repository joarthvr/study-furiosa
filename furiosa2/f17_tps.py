import time

from common import get_llm

llm = get_llm(max_tokens=500)

prompt = "NPU의 특징을 자세히 설명해줘."

start = time.perf_counter()

res = llm.invoke(prompt)

elapsed = time.perf_counter() - start

tokens = (res.usage_metadata or {}).get("output_tokens", 0)

tps = tokens / elapsed

print("출력 토큰: ", tokens)
print("전체 시간: ", round(tokens, 2))
print("TPS: ", round(tps, 2))

"""
출력 토큰:  500
전체 시간:  500
TPS:  102.63
"""
