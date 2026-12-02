# lab/mcp · 드라이버를 MCP 서버로

목적: Claude Code와 Hermes가 **같은 인터페이스**로 장비를 읽고, 승인된 실험을 큐에 넣게 한다.

## 노출하는 도구 (읽기/쓰기 구분 엄수)
| 도구 | 종류 | 설명 |
|---|---|---|
| `status(instrument)` | 읽기 | `Instrument.status()` |
| `bounds(instrument)` | 읽기 | 허용 범위 |
| `recent_entries(n)` | 읽기 | ELN 최근 n개 |
| `propose(instrument, params, reason)` | 쓰기(큐) | `queue.json`에 `pending` 상태로 추가. 실행은 하지 않음 |

`run`은 MCP로 노출하지 않습니다. 실행은 오케스트레이터가 승인 상태를 확인한 뒤 합니다 (`lab/safety.md` 1항).

## 구현
`server.py`는 `mcp` 파이썬 SDK(FastMCP) 기반 뼈대입니다.
```bash
pip install "mcp[cli]"
python3 lab/mcp/server.py            # stdio
```
Claude Code 등록 예: `claude mcp add lab -- python3 /path/to/lab/mcp/server.py`
Hermes는 설정 파일의 mcp 서버 항목에 같은 명령을 넣습니다.
