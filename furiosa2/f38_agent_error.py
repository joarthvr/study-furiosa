from common import get_llm
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.tools import tool


@tool
def add(a: int, b: int) -> int:
    """두 정수를 더합니다."""
    return a + b


@tool
def subtract(a: int, b: int) -> int:
    """두 정수를 뺍니다."""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """두 정수를 곱합니다."""
    return a * b


@tool
def divide(a: int, b: int) -> float:
    """두 정수를 나눕니다."""
    return a / b


QUESTION = "divide 도구를 반드시 호출해서 10을 0으로 나눈 결과를 알려줘."
TOOLS = [add, subtract, multiply, divide]

llm = get_llm(max_tokens=500)

agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=("계산이 필요하면 도구를 사용하세요.도구 실행에 실패하면 오류를 설명하세요."),
    # ? 에이전트한테 지시를 내리는 프롬프트
)

print("질문: ", QUESTION)

try:
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": QUESTION,
                },
            ]
        },
        config={"recursion_limit": 20},
    )

    print("---------------------------------")
    for i, msg in enumerate(result["messages"]):
        print(f"{i + 1}번째 메시지")
        print(f"타입: {type(msg).__name__}")

        if isinstance(msg, AIMessage) and msg.tool_calls:
            for call in msg.tool_calls:
                print("도구: ", call["name"])
                print("전달 인자: ", call["args"])

        if isinstance(msg, ToolMessage):
            print("도구 결과: ", msg.content)
    print("---------------------------------")

    print("최종 답변: ", result["messages"][-1].content)
except ZeroDivisionError as e:
    print("0으로 나눌 수 없습니다.", e)
except Exception as e:
    print("Agent 실행 오류: ", e)
