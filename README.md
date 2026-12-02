# autograde · AK Lab AI 운영 레포

ChatGPT, Claude, Hermes, Muse를 **역할 분담**해서 쓰기 위한 단일 진실 소스(single source of truth)입니다.
모든 도구는 이 레포를 읽고 쓰기만 합니다. 채팅창의 기억 기능에는 의존하지 않습니다.

## 구조

```
CLAUDE.md / AGENTS.md     모든 에이전트가 읽는 공통 규칙 (내용 동일)
docs/                     설계 문서, 모델 라우팅 정책
skills/                   SKILL.md 형식 스킬. Claude Code, Codex, Hermes가 공유
prompts/council/          리뷰 위원회용 심사위원·통합 프롬프트
proposals/                프로포절. _template 복사해서 시작
papers/                   논문. _template 복사해서 시작
lab/                      자동화 랩: drivers → mcp → orchestration(Hermes) → decision → eln
scripts/                  체크리스트 검사, 리뷰 위원회 실행, 인용 검증
memory/                   랩 프로필, 결정 기록 (에이전트 장기 기억)
```

## 빠른 시작

```bash
make setup                          # 선택 의존성 설치
make new-proposal NAME=nsf-career   # proposals/nsf-career 생성
make check PROPOSAL=nsf-career      # 분량·필수 섹션 검사
make council FILE=proposals/nsf-career/aims.md RUBRIC=prompts/council/reviewer_nsf.md
make cite BIB=papers/my-paper/refs.bib
```

## 도구별 역할 (요약)

| 도구 | 역할 |
|---|---|
| Claude (Claude Code) | 메인 작가, 레포 기반 코딩, 랩 자동화 코드, MCP 연동 |
| ChatGPT | 문헌·펀딩 지형 조사(Deep Research), 2차 리뷰어, Codex 병렬 코딩 |
| Hermes (셀프호스팅) | 랩 서버 상주. cron, 장비 모니터링, 알림, 미공개 데이터·저비용 반복 작업 |
| Muse | 아이디어 발산, 리뷰 위원회의 세 번째 시각 |

자세한 설계는 `docs/architecture.md`, 라우팅 정책은 `docs/model-routing.md`를 보세요.
