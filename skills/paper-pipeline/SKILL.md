---
name: paper-pipeline
description: 데이터→그림→초안→인용 검증→위원회 리뷰→투고 순서로 논문 작업을 진행한다. "논문 초안", "리뷰어 답변", "인용 검증" 요청 시 사용.
---

# paper-pipeline

## 절차
1. `papers/<이름>/outline.md`의 핵심 주장과 그림 계획을 확인한다. 비어 있으면 먼저 사용자와 채운다.
2. `analysis/`에 그림 재생성 코드를 둔다. 수치는 코드 출력에서만 가져온다.
3. `draft.md` 작성. 섹션은 `paper.toml`과 일치.
4. 인용은 `refs.bib`에 DOI가 있는 항목만. 추가 필요 시 DOI를 먼저 확인하고 bib에 넣는다.
   ```bash
   python3 scripts/verify_citations.py papers/<이름>/refs.bib
   ```
5. 위원회 리뷰:
   ```bash
   python3 scripts/council.py papers/<이름>/draft.md --rubric prompts/council/reviewer_paper.md --no-anthropic
   ```
6. `reviews/RESOLUTION.md` 작성 → 승인 → 수정 → `check_proposal.py papers/<이름>` 으로 분량 확인.
7. 투고 후 리뷰어 코멘트는 `reviews/journal-round1.md`에 붙이고, 답변서는 같은 reconcile 절차로 만든다.

## 금지
- 모델 기억으로 인용 생성.
- 그림 수치를 본문에 손으로 타이핑.
