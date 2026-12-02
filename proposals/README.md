# proposals/
`make new-proposal NAME=<이름>` 으로 `_template`을 복사해 시작합니다.

폴더 구성과 담당:
| 파일 | 담당 | 내용 |
|---|---|---|
| `call.md` | 사람 → Claude | 공고 원문 또는 요약, 마감, 링크 |
| `checklist.md` | Claude | 공고에서 추출한 요구사항·심사기준 체크리스트 |
| `landscape.md` | ChatGPT Deep Research | 선행 과제, 경쟁 그룹, 예비 데이터 공백 |
| `aims.md` | Claude | Specific Aims 초안 |
| `proposal.md` | Claude | 본문. 섹션은 `proposal.toml`의 `required_sections`와 일치 |
| `proposal.toml` | 사람 | 분량 제한, 필수 섹션. `scripts/check_proposal.py`가 읽음 |
| `reviews/` | council.py, Muse(수동) | 날짜별 리뷰, `RESOLUTION.md` |
