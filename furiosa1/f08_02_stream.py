from furiosa1.common import get_llm

INPUT = "NPU와 GPU의 차이점을 설명해줘"

llm = get_llm()


for chunk in llm.stream(INPUT):
    print(chunk.content, end="", flush=True)
