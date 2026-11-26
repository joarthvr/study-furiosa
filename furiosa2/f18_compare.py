import time

from common import get_llm

llm = get_llm(max_tokens=3000)

prompts = [
    "NPU란?",
    "NPU와 GPU의 차이를 5가지 설명해줘",
    "NPU의 구조와 장점, 활용 분야를 자세히 설명해줘.",
]
for prompt in prompts:
    start = time.perf_counter()
    res = llm.invoke(prompt)
    elapsed = time.perf_counter() - start

    usage_metadata = getattr(res, "usage_metadata", None) or {}
    input_tokens = usage_metadata.get("input_tokens", 0)
    output_tokens = usage_metadata.get("output_tokens", 0)

    print("질문: ", prompt)

    print("입력 토큰: ", input_tokens)
    print("출력 토큰: ", output_tokens)
    print("시간: ", round(elapsed, 2), "초")
    print("---------------------------------------------------------")
