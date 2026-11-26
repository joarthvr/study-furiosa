"""
furiosa-llm serve furiosa-ai/Qwen3-8B-FP8
furiosa-llm serve furiosa-ai/gpt-oss-20b
furiosa-llm serve furiosa-ai/Llama-3.1-8B-Instruct (x)
furiosa-llm serve furiosa-ai/Meta-Llama-3.1-8B-Instruct-FP8-dynamic
furiosa-llm serve google/gemma-4-E4B-it(x)
furiosa-llm serve furiosa-ai/Qwen3-4B-FP8
"""

from langchain_openai import ChatOpenAI
from pydantic import SecretStr

base_url = "http://127.0.0.1:8000/v1"

llm = ChatOpenAI(
    base_url=base_url,
    api_key=SecretStr("EMPTY"),
)

# ! 추론 ---------------------------------------------------------------
res = llm.invoke("NPU와 GPU의 차이점을 설명해줘")

print(res.content)
