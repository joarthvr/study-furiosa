from common import get_cache_metrics, run_once

prefix = "NPU 추론 최적화에 대한 설명입니다." * 150

for i in range(1, 5):
    print(f"------ {i}회 요청 ------")
    prompt = prefix + f"질문 {i}: KV Cache란?"

    before = get_cache_metrics()
    result = run_once(prompt, 100)
    after = get_cache_metrics()

    hits = after["hits"] - before["hits"]
    queries = after["queries"] - before["queries"]

    if queries > 0:
        hit_rate = hits / queries if queries > 0 else 0.0
    else:
        hit_rate = 0

    print("응답 시간: ", round(result["elapsed"], 3))
    print("입력 토큰: ", result["input_tokens"])
    print("이번 조회 횟수 ", int(queries))
    print("이번 적중 횟수 ", int(hits))
    print("이번 적중률 ", round(hit_rate, 2), "%")

    get_cache_metrics(is_print=True)
