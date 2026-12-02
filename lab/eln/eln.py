"""Minimal electronic lab notebook: append-only JSONL, one file per day."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

ENTRIES = Path(__file__).resolve().parent / "entries"


def record(instrument: str, params: dict[str, Any], result: dict[str, Any], **meta: Any) -> dict[str, Any]:
    ENTRIES.mkdir(exist_ok=True)
    entry = {"ts": time.time(), "instrument": instrument, "params": params, "result": result, **meta}
    day = time.strftime("%Y-%m-%d", time.localtime(entry["ts"]))
    with (ENTRIES / f"{day}.jsonl").open("a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def recent(n: int = 10, since: float | None = None) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for p in sorted(ENTRIES.glob("*.jsonl"), reverse=True):
        for line in p.read_text().splitlines():
            e = json.loads(line)
            if since is None or e["ts"] >= since:
                rows.append(e)
        if len(rows) >= n and since is None:
            break
    rows.sort(key=lambda e: e["ts"], reverse=True)
    return rows[:n] if since is None else rows


if __name__ == "__main__":
    if "--demo" in sys.argv:
        record("demo_reactor", {"temperature_c": 80}, {"yield": 91.2}, exp_id="demo")
    for e in recent(5):
        print(json.dumps(e))
