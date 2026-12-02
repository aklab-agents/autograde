# lab/decision · 다음 실험 선택

- 선택은 **알고리즘**이 합니다. `loop.py`는 관측(observe) → 제안(suggest) 인터페이스와 간단한 베이스라인(랜덤·그리드)을 제공합니다.
- 실제 운용은 `botorch`/`ax` 또는 `scikit-optimize`로 `Strategy`를 구현해 교체합니다.
- LLM의 자리: `explain(history)` 같은 **읽기 전용** 보조. 이상치 설명, 가설 제안, 다이제스트 문장화. 제안 파라미터를 LLM이 직접 만들지 않습니다.
- 제안은 `queue.json`에 `pending`으로 들어가고, 사람 또는 사전 승인 정책이 `approved`로 바꿔야 실행됩니다.
