'''
furiosa-llm serve furiosa-ai/Qwen3-8B-FP8
furiosa-llm serve furiosa-ai/gpt-oss-20b
furiosa-llm serve furiosa-ai/Llama-3.1-8B-Instruct (x)
furiosa-llm serve furiosa-ai/Meta-Llama-3.1-8B-Instruct-FP8-dynamic
furiosa-llm serve google/gemma-4-E4B-it(x)
furiosa-llm serve furiosa-ai/Qwen3-4B-FP8
'''
from openai import OpenAI

client = OpenAI(
    base_url='http://127.0.0.1:8000/v1',
    api_key='Empty',
)
# ! 모델 ---------------------------------------------------------------

models = client.models.list()
model_id = models.data[0].id

print('모델: ', model_id)

# ! 추론 ---------------------------------------------------------------
res = client.chat.completions.create(
    model = model_id,
    messages=[
        {
            'role':'user',
            'content':'you must speak korean what is wisdom in life?',
        }
    ],
    max_tokens=10000,
)

print(res.choices[0].message.content)

