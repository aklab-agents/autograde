#!/usr/bin/env bash
# 매일 22:00. ELN 요약만 커밋 (원시 jsonl은 gitignore). 랩 서버에서 실행.
set -euo pipefail
cd "$(dirname "$0")/../../../.."
python3 - <<'PY'
import json, time
from pathlib import Path
from lab.eln.eln import recent
rows = recent(1000, since=time.time() - 86400)
out = Path("lab/eln/daily")
out.mkdir(exist_ok=True)
day = time.strftime("%Y-%m-%d")
ok = sum(1 for r in rows if "error" not in r["result"])
(out / f"{day}.md").write_text(
    f"# ELN {day}\n\n- 실험 수: {len(rows)}\n- 성공: {ok}\n- 실패: {len(rows)-ok}\n\n"
    + "\n".join(f"- {r.get('exp_id','?')} · {r['instrument']} · {json.dumps(r['params'])} → {json.dumps(r['result'])}" for r in rows)
)
PY
git add lab/eln/daily
git diff --cached --quiet || git commit -m "eln: daily summary $(date +%F)"
git push origin HEAD || echo "push failed; will retry tomorrow"
