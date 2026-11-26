from openai import OpenAI

BASE_URL = "http://127.0.0.1:8000/v1"
MAX_TOKENS = 1000

client = OpenAI(
    base_url=BASE_URL,
    api_key="EMPTY",
)
# ! 모델 ---------------------------------------------------------------

model_id = client.models.list().data[0].id

print("모델: ", model_id)

# ! 추론 ---------------------------------------------------------------
streaming = client.chat.completions.create(
    model=model_id,
    messages=[
        {
            "role": "user",
            "content": "you must speak korean what is wisdom in life?",
        }
    ],
    max_tokens=MAX_TOKENS,
    stream=True,
)

for chunk in streaming:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
