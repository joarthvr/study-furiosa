import time

from common import get_cache_metrics, get_llm

llm = get_llm(max_tokens=100)

start = time.perf_counter()
res = llm.invoke("NPU 장점을 세가지 설명해줘.")
elapsed = time.perf_counter() - start
usage = res.usage_metadata or {}


print("응답:", res.content)
print("지연시간: ", round(elapsed, 3), "초")
print("입력 토큰: ", usage.get("input_tokens", 0))
print("출력 토컨: ", usage.get("output_tokens", 0))

"""
전체 요청:  23
전체 소요 시간: 7.881 초
요청 처리량 2.918 req/s
"""
