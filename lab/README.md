# lab/ · 자동화 랩 (self-driving lab)

```
drivers/        장비 드라이버. Instrument 상속 + bounds 검증 필수
mcp/            드라이버를 MCP 서버로 노출 (Claude Code, Hermes 공용 인터페이스)
orchestration/  Hermes 상주 에이전트: 실험 큐, cron 점검, 알림, 다이제스트
decision/       다음 실험 조건 선택 알고리즘 (BO). LLM은 설명·가설까지만
eln/            전자 실험노트 자동 기록 (jsonl) → papers/ 로 연결
config/         장비·채널 설정 (예시 파일만 커밋, 실제 값은 gitignore)
safety.md       반드시 읽을 안전 규칙
```

## 데이터 흐름
```
decision.suggest() ─▶ queue.json ─▶ orchestration(Hermes) ─▶ mcp ─▶ drivers ─▶ 장비
                                              │                           │
                                              ▼                           ▼
                                      알림 / 다이제스트            eln/entries/*.jsonl ─▶ decision.observe()
```

## 시작하기
```bash
python3 lab/drivers/demo_instrument.py      # 더미 장비로 bounds 검증 확인
python3 lab/decision/loop.py --demo         # 그리드/랜덤 제안 루프 데모
python3 lab/eln/eln.py --demo               # ELN 기록 데모
```
