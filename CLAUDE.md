# 공통 에이전트 규칙 (CLAUDE.md = AGENTS.md)

이 파일은 Claude Code, Codex, Hermes 등 이 레포에서 동작하는 모든 에이전트가 읽습니다.
`AGENTS.md`는 이 파일의 심볼릭 링크입니다. 한 곳만 수정하세요.

## 레포의 역할
- 이 레포가 기억입니다. 결정, 맥락, 산출물은 모두 파일로 남깁니다. 채팅 메모리에 의존하지 않습니다.
- 랩 프로필과 선호는 `memory/lab-profile.md`, 주요 결정은 `memory/decisions.md`에 기록합니다.
- 작업을 시작할 때 `memory/` 두 파일과 해당 프로젝트 폴더의 `README.md`를 먼저 읽습니다.

## 글쓰기 (프로포절·논문)
- 초안은 마크다운으로 작성합니다. 섹션 제목은 `proposal.toml` / `paper.toml`의 `required_sections`와 일치시킵니다.
- 인용은 절대 모델 기억으로 쓰지 않습니다. `.bib`에 DOI가 있는 항목만 인용하고, `scripts/verify_citations.py`를 통과해야 합니다.
- 리뷰는 위원회 패턴으로 받습니다: 작성 모델 ≠ 리뷰 모델. `scripts/council.py` 사용.
- 리뷰 결과는 `reviews/` 폴더에 날짜별로 남기고, 반영한 내용은 `reviews/RESOLUTION.md`에 요약합니다.
- 분량 검사(`scripts/check_proposal.py`)를 통과하지 않은 파일을 "완료"라고 보고하지 않습니다.

## 코드 (랩 자동화)
- 장비 드라이버는 `lab/drivers/base.py`의 `Instrument`를 상속하고, 모든 명령 파라미터는 `bounds`로 검증합니다.
- LLM은 하드웨어를 직접 구동하지 않습니다. LLM 역할은 로그 해석, 이상 설명, 가설 제안까지입니다.
- 다음 실험 조건 선택은 `lab/decision/`의 검증 가능한 알고리즘(BO 등)이 합니다.
- 새 레시피, 범위 밖 파라미터, 안전 인터록 변경은 사람 승인이 필요합니다. `lab/safety.md` 참조.
- 미공개 데이터는 외부 API로 보내지 않습니다. 셀프호스팅 Hermes 또는 로컬 모델에서 처리합니다.

## 모델 라우팅
- `docs/model-routing.md`를 따릅니다. 요약: 초안·깊은 추론은 프론티어 모델, 요약·1차 리뷰는 중간 모델, 로그·상태 요약은 로컬/오픈 모델.

## 커밋
- 프로포절 제출본은 `git tag proposal/<이름>/submitted-YYYYMMDD`로 고정합니다.
- 논문 투고본은 `git tag paper/<이름>/v1-submitted` 형식으로 고정합니다.
