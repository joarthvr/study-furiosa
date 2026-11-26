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


TOOLS = [add, subtract, multiply, divide]

llm = get_llm(max_tokens=500)

agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=(
        "당신은 계산 전문 Agent입니다. "
        "계산이 필요하면 등록된 도구를 사용하세요. "
        "여러 단계의 계산은 순서대로 수행하세요. "
        "계산 오류가 발생하면 사용자에게 설명하세요."
    ),
    # ? 에이전트한테 지시를 내리는 프롬프트
)


# Agent 함수
def run_agent(question):
    print("질문: ", question)
    try:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": question}]},
            config={"recursion_limit": 20},
        )
    except ZeroDivisionError as e:
        print("0으로 나눌 수 없습니다.", e)
        return None
    except Exception as e:
        print("Agent 실행 오류: ", e)
        return None

    print("---------------------------------")
    for msg in result["messages"]:
        if isinstance(msg, AIMessage) and msg.tool_calls:
            for call in msg.tool_calls:
                print("도구: ", call["name"])
                print("전달 인자: ", call["args"])
        if isinstance(msg, ToolMessage):
            print("도구 결과: ", msg.content)
    print("---------------------------------")

    # Qwen3 사고 과정(<think>...</think>)은 제외하고 출력
    answer = result["messages"][-1].content.split("</think>")[-1].strip()
    print("최종 답변: ", answer)

    return result


while True:
    try:
        question = input("계산할 질문을 입력하세요 (종료: q): ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nAgent 종료")
        break

    if question.lower() == "q":
        print("Agent 종료")
        break
    if not question:
        continue
    run_agent(question)
