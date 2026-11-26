import time

from langchain_openai import ChatOpenAI
from pydantic import SecretStr

BASE_URL = "http://127.0.0.1:8000/v1"
MAX_TOKENS = 1000

llm = ChatOpenAI(
    base_url=BASE_URL,
    api_key=SecretStr("EMPTY"),
    temperature=0,
    model_kwargs={"max_tokens": MAX_TOKENS},
    top_p=0.9,
)

# ! 추론 ---------------------------------------------------------------
start = time.perf_counter()
res = llm.invoke("NPU와 GPU의 차이점을 설명해줘")
end = time.perf_counter()
elasped = round(end - start, 2)


# print(res.content)
print("추론시간: ", elasped, "초")
print("출력토큰: ", MAX_TOKENS)
print("평균 처리량: ", round(MAX_TOKENS / elasped, 2), "tokens/s")
