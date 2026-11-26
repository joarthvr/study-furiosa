import time

from common import get_llm

llm = get_llm(max_tokens=100)

prompts = [f"NPU 추론 최적화 방법 {i} 번을 설명해줘" for i in range(8)]

start = time.perf_counter()

for p in prompts:
    llm.invoke(p)

elapsed = time.perf_counter() - start

print("전체 요청: ", p)
print("전체 소요 시간:", round(elapsed, 3), "초")
print("요청 처리량", round(len(p) / elapsed, 3), "req/s")

'''
전체 요청:  NPU 추론 최적화 방법 7 번을 설명해줘
전체 소요 시간: 7.832 초
요청 처리량 2.937 req/s
'''