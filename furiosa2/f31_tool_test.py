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
print("일반 응답 :", response.content)
print("==========================================")
print("Tool Calls", response.tool_calls)
print("Metadata :", response.response_metadata)

# Results
# add
# 두 점수를 더합니다.
# {'aaa': {'title': 'Aaa', 'type': 'integer'}, 'bbb': {'title': 'Bbb', 'type': 'integer'}}
# 일반 응답 : <think>
# Okay, the user wants to add 237341 and 3123321 using the add function. Let me check the function parameters.
#  The function requires two integers, aaa and bbb. So I need to pass these two numbers as arguments. Let me make sure the numbers are correct.
#  237341 plus 3123321 should be the sum. The function should handle that. I'll structure the tool call with the names aaa and bbb for the parameters.
# </think>
# ==========================================
# Tool Calls [{'name': 'add', 'args': {'aaa': 237341, 'bbb': 3123321}, 'id': 'call-3f8e56190a72472a8908a28df20b8001', 'type': 'tool_call'}]
# Metadata :  {'token_usage': {'completion_tokens': 163, 'prompt_tokens': 179, 'total_tokens': 342, 'completion_tokens_details':
#  {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details':
#  {'audio_tokens': 0, 'cache_write_tokens': None, 'cached_tokens': 178}}, 'model_provider': 'openai', 'model_name': 'furiosa-ai/Qwen3-4B-FP8',
#  'system_fingerprint': None, 'id': 'chat-eace48dda66b48a485153df72e2747cb', 'finish_reason': 'tool_calls', 'logprobs': None}
