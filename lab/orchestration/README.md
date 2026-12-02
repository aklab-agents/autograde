# lab/orchestration · 실행 계층

`run_queue.py`가 `state/queue.json`을 읽어 `approved` 항목만 실행하고 ELN에 기록합니다.
Hermes는 이 스크립트를 cron으로 돌리고, 결과를 알림 채널로 보냅니다. Hermes 설정은 `hermes/`.

상태 전이: `pending` → (사람/정책 승인) → `approved` → `running` → `done` | `failed`

```bash
python3 lab/orchestration/run_queue.py            # approved 항목 1회 처리
python3 lab/orchestration/run_queue.py --approve exp-123 --by "AK"   # 승인 기록
```
