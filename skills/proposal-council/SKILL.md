---
name: proposal-council
description: 프로포절 초안을 여러 모델 심사위원에게 기준표 기반으로 리뷰받고 통합 계획을 만든다. "프로포절 리뷰", "council 돌려", "심사위원 관점" 요청 시 사용.
---

# proposal-council

## 절차
1. `memory/lab-profile.md`와 해당 `proposals/<이름>/call.md`, `checklist.md`를 읽는다.
2. 기관에 맞는 기준표를 고른다: NSF → `prompts/council/reviewer_nsf.md`, NIH → `reviewer_nih.md`, 그 외 → `reviewer_generic.md`.
3. 실행:
   ```bash
   python3 scripts/council.py proposals/<이름>/aims.md --rubric prompts/council/reviewer_nsf.md --no-anthropic
   ```
   작성 모델이 Claude이므로 `--no-anthropic`으로 Claude 리뷰어를 뺀다.
4. Muse 리뷰가 필요하면 기준표 + 초안을 사용자에게 붙여 넣을 수 있게 출력하고, 결과를 `reviews/YYYYMMDD-muse.md`로 저장하도록 안내한다.
5. `prompts/council/reconcile.md`를 따라 `reviews/RESOLUTION.md`를 작성한다. 초안은 아직 고치지 않는다.
6. 사용자가 승인하면 RESOLUTION 순서대로 초안을 수정하고, `scripts/check_proposal.py`를 돌려 통과를 확인한다.

## 금지
- 리뷰 없이 "좋아 보인다"고 끝내지 않는다.
- 리뷰에서 나온 인용 제안을 검증 없이 삽입하지 않는다.
