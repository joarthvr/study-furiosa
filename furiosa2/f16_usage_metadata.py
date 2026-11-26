from common import get_llm

llm = get_llm(max_tokens=500)


res = llm.invoke("NPU란 무엇인가")


print(res.content)
print("----------------------------------------------------")
print(res.usage_metadata)
