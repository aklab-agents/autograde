# Hermes 설정 (랩 서버 상주 에이전트)

Hermes Agent는 랩 서버에서 24시간 돌며 이 레포를 클론해 둡니다. 역할은 **읽기, 실행(승인된 큐), 알림**입니다. 작문이나 의사결정은 하지 않습니다.

## 준비
1. 랩 서버에 Hermes 설치 후 이 레포 클론.
2. 스킬 공유: `ln -s /path/to/autograde/skills ~/.hermes/skills/autograde`
3. 시스템 프롬프트/페르소나에 `CLAUDE.md` 내용을 포함 (또는 파일을 읽도록 지시).
4. 모델: 로컬/오픈 모델을 기본으로. 미공개 데이터가 지나갑니다.
5. MCP: `lab/mcp/server.py`를 mcp 서버로 등록.
6. 알림 채널(Slack/Telegram/Discord) 토큰은 Hermes 설정에만, 레포에는 넣지 않음.

## cron (예시는 `cron/` 폴더)
| 주기 | 작업 | 스킬/스크립트 |
|---|---|---|
| 매 10분 | 승인된 큐 실행 | `python3 lab/orchestration/run_queue.py` |
| 매 30분 | 장비 status 점검, 이상 시 알림 | `cron/health_check.md` |
| 매일 08:00 | 일일 다이제스트 | `skills/lab-digest` |
| 매일 22:00 | ELN 변경 커밋·푸시 | `cron/commit_eln.sh` |

## 금지
- `Instrument.run()` 직접 호출. 반드시 `run_queue.py` 경로.
- `queue.json`의 `approved_by`를 Hermes가 채우는 것. 승인은 사람.
