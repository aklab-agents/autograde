# 설계: 4개 AI 도구를 하나의 시스템으로

## 원칙
1. **모델을 고르지 말고 역할을 배정한다.** 도구별 강점에 맞춰 단계마다 담당을 정한다.
2. **단일 진실 소스는 이 레포다.** 문맥 분산이 비효율의 주원인이다. 채팅 메모리에 의존하지 않는다.
3. **상시 가동 오케스트레이터는 하나(Hermes).** 나머지는 사람이 쓰는 사고 도구이거나 Hermes/Claude Code가 호출하는 API다.
4. **고위험 문서는 위원회 패턴.** 작성 모델 ≠ 리뷰 모델. 실제 심사 기준표로 비판받고 통합한다.

## 역할 분담

| 도구 | 주 역할 | 쓰지 말 것 |
|---|---|---|
| Claude (Claude Code + claude.ai) | 장문 초안·수정, 레포 기반 코딩, 랩 자동화 코드, MCP 연동 | 저가치 반복 작업 |
| ChatGPT (Deep Research, Codex) | 문헌·펀딩 지형 조사, 2차 리뷰어, 병렬 코딩, 다이어그램 | 최종 원고 통합 (문체 혼재) |
| Hermes (셀프호스팅) | 랩 서버 상주. cron, 장비 모니터링, 알림, 로컬 모델로 미공개 데이터 처리 | 고난도 작문 |
| Muse | 아이디어 발산, 위원회의 세 번째 시각 | 자동화 핵심 경로 |

## 파이프라인

### 프로포절
1. 공고 → `proposals/<이름>/call.md`. Claude가 요구사항·심사기준을 `checklist.md`로 추출.
2. ChatGPT Deep Research → `landscape.md` (선행 과제, 경쟁 그룹, 예비 데이터 공백).
3. Claude가 `aims.md` 초안.
4. `scripts/council.py`로 ChatGPT·Muse(또는 로컬 모델)에게 기준표 기반 비판 → `reviews/`.
5. Claude가 비판 통합, `reviews/RESOLUTION.md` 기록.
6. `scripts/check_proposal.py`로 분량·필수 섹션 검사 → 통과 후 `git tag`.

### 논문
데이터 분석(Claude Code/Codex) → 그림 → `draft.md` → `.bib` DOI 검증 → 위원회 리뷰 → 투고 → 리뷰어 답변서(같은 흐름).

### 자동화 랩 (self-driving lab)
```
lab/drivers/       장비 드라이버. Instrument 상속, bounds 검증 필수
lab/mcp/           드라이버를 MCP 서버로 노출 → Claude Code와 Hermes가 같은 인터페이스 사용
lab/orchestration/ Hermes 상주. 실험 큐, cron 점검, 이상 알림, 일일 다이제스트
lab/decision/      다음 조건 선택은 알고리즘(BO). LLM은 설명·가설까지만
lab/eln/           전자 실험노트 자동 기록 → 논문 파이프라인으로 연결
```
안전 규칙은 `lab/safety.md`.

## 도입 순서
1. 1주차: 이 레포 + 규칙 파일. 스킬은 `skills/`에 한 번만.
2. 2주차: 프로포절 파이프라인 1회 완주.
3. 3주차: 랩 서버에 Hermes, 알림·다이제스트만 연결.
4. 2개월차: 장비 MCP 서버 하나씩 추가, BO 루프 연결.

## 흔한 실패
- 채팅창마다 맥락 재설명 → 레포가 기억을 맡는다.
- 모델이 만든 인용 그대로 사용 → DOI 검증 필수.
- 제어 루프에 LLM 삽입 → 설명·제안까지만.
- 미공개 데이터 외부 전송 → Hermes/로컬 모델. ChatGPT 학습 제외 설정 확인.
