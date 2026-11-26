from common import get_llm
from langchain.agents import create_agent
from langchain_core.tools import tool


@tool
def add(a: int, b: int) -> int:
    """두 정수를 더합니다."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """두 정수를 곱합니다."""
    return a * b


llm = get_llm(max_tokens=500)
agent = create_agent(
    model=llm,
    tools=[add, multiply],
    system_prompt="계산이 필요하면 도구를 사용하세요",
    # ? 에이전트한테 지시를 내리는 프롬프트
)

result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "33과 7을 곱한 후 4를 더해줘.",
            }
        ]
    }
)


print("---------------------------------")
# print(result)
print("---------------------------------")

from langchain_core.messages import AIMessage

for i, msg in enumerate(result["messages"]):
    print(f"{i + 1}번째 메시지")
    print(f"타입: {type(msg).__name__}")
    # print(f"내용: {msg.content}")

    if isinstance(msg, AIMessage) and msg.tool_calls:
        for call in msg.tool_calls:
            print("도구: ", call["name"])
            print("전달 인자: ", call["args"])


# print("최종 답변: ", result["messages"][-1].content)
