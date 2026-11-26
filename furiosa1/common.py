from langchain_openai import ChatOpenAI
from pydantic import SecretStr

BASE_URL = "http://127.0.0.1:8000/v1"
INPUT = "NPU와 GPU의 차이점을 설명해줘"


def get_llm(max_tokens=1000, temperature=0, top_p=0.9):
    llm = ChatOpenAI(
        base_url=BASE_URL,
        api_key=SecretStr("EMPTY"),
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=top_p,
    )
    return llm
