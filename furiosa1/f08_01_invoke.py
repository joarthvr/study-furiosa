from furiosa1.common import get_llm

llm = get_llm(
    max_tokens=1000,
    temperature=0,
    top_p=1.0,
)

res = llm.invoke("NPU와 GPU의 차이점을 설명해줘")

print(res.content)
