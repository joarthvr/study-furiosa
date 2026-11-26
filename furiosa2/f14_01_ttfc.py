# ? time to first chunk

import time

from common import get_llm

llm = get_llm()

prompt = "NPU의 장점을 자세히 설명해줘"

start = time.perf_counter()
first_time = None

for chunk in llm.stream(prompt):
    if chunk.content:
        if first_time is None:
            first_time = time.perf_counter() - start
        print(chunk.content, end="", flush=True)

print("---------------------------------------------------------")
if first_time is not None:
    print("첫 컨텐츠 응답시간: ", round(first_time, 2), "초")
else:
    print("첫 컨텐츠 응답시간: 응답 없음")
