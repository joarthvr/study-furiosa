"""
furiosa-llm serve furiosa-ai/Qwen3-8B-FP8 --devices npu:7 --host 127.0.0.1 --port 8000

"""

from furiosa2.common import get_llm

llm = get_llm()

prompt = "NPU와 GPU의 차이는?"


res = llm.invoke(prompt)

print(res.content)
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

BASE_URL = "http://127.0.0.1:8000/v1"
INPUT = "NPU와 GPU의 차이점을 설명해줘"


def get_llm(max_tokens=1000, temperature=0, top_p=0.9):
    llm = ChatOpenAI(
        base_url=BASE_URL,
        api_key=SecretStr("EMPTY"),
        temperature=temperature,
        model_kwargs={"max_tokens": max_tokens},
        top_p=top_p,
    )
    return llm
