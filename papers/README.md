# papers/
`make new-paper NAME=<이름>` 으로 시작합니다.

| 파일 | 담당 | 내용 |
|---|---|---|
| `outline.md` | Claude + 사람 | 핵심 주장, 그림 계획, 타깃 저널 |
| `analysis/` | Claude Code / Codex | 노트북·스크립트. 그림은 코드로 재생성 가능해야 함 |
| `draft.md` | Claude | 본문 |
| `refs.bib` | Zotero export | DOI 필수. `scripts/verify_citations.py` 통과 |
| `paper.toml` | 사람 | 저널 분량 제한 |
| `reviews/` | council.py | 위원회 리뷰, 투고 후 리뷰어 답변서 |
