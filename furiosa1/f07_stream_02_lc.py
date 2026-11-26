from langchain_openai import ChatOpenAI
from pydantic import SecretStr

BASE_URL = "http://127.0.0.1:8000/v1"
MAX_TOKENS = 1000
INPUT = "NPU와 GPU의 차이점을 설명해줘"

llm = ChatOpenAI(
    base_url=BASE_URL,
    api_key=SecretStr("EMPTY"),
    temperature=0,
    model_kwargs={"max_tokens": MAX_TOKENS},
    top_p=0.9,
)


for chunk in llm.stream(INPUT):
    print(chunk.content, end="", flush=True)
