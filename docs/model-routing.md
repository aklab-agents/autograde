# 모델 라우팅 정책

| 티어 | 용도 | 예 |
|---|---|---|
| 프론티어 | 초안 작성, 깊은 추론, 리뷰 통합, 복잡한 코딩 | Claude Opus, GPT 최상위 |
| 중간 | 요약, 1차 리뷰 패스, 체크리스트 추출, 단순 코딩 | Claude Sonnet, GPT mini급 |
| 로컬/오픈 | 로그 모니터링, 장비 상태 요약, 미공개 데이터 처리, 야간 배치 | Hermes + 오픈 모델 |

## 규칙
- 비용이 큰 모델은 "사람이 읽을 최종 문장"을 만들 때만 쓴다.
- 미공개 데이터(원시 측정값, 미투고 결과)는 로컬 티어에서만 처리한다.
- 같은 모델에게 작성과 평가를 둘 다 시키지 않는다.
- 리뷰 위원회 기본 구성: 작성 Claude / 리뷰 ChatGPT + 로컬(Hermes) 또는 Muse / 통합 Claude.

## scripts/council.py 매핑
`.env`의 키가 있는 리뷰어만 자동 참여합니다.
- `ANTHROPIC_API_KEY` → Claude 리뷰어 (작성 모델이 Claude면 `--no-anthropic`으로 제외)
- `OPENAI_API_KEY` → ChatGPT 리뷰어
- `LOCAL_BASE_URL` → Hermes/로컬 OpenAI 호환 리뷰어
- Muse는 API 접근이 제한적이므로 수동: 프롬프트를 붙여 넣고 결과를 `reviews/`에 `muse.md`로 저장
