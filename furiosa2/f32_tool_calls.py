from common import get_llm
from langchain_core.tools import tool


# 1. 도구 정의
@tool
def add(aaa: int, bbb: int) -> int:
    """두 점수를 더합니다."""
    return aaa + bbb


print(add.name)  # 함수명
print(add.description)  # add 함수의 주석
print(add.args)

# 2. llm 생성
llm = get_llm(max_tokens=200)

# 3 .도구 등록
llm_with_tools = llm.bind_tools([add])

# 4. 질문
response = llm_with_tools.invoke("237341과 3123321을 add로 더해줘")

# 5. 결과확인
for call in response.tool_calls:
    print("tool 이름 :", call["name"])
    print("매개 변수 :", call["args"])
    print("호출 ID :", call["id"])

# Results
# add
# 두 점수를 더합니다.
# {'aaa': {'title': 'Aaa', 'type': 'integer'}, 'bbb': {'title': 'Bbb', 'type': 'integer'}}
# tool 이름 : add
# 매개 변수 : {'aaa': 237341, 'bbb': 3123321}
# 호출 ID : call-9882df2e12a341a6919d529ed24a96bb
