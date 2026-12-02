"""Execute approved queue items. The only place that calls Instrument.run()."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lab.drivers.demo_instrument import DemoReactor  # noqa: E402
from lab.eln.eln import record  # noqa: E402

QUEUE = Path(__file__).resolve().parent / "state" / "queue.json"
INSTRUMENTS = {"demo_reactor": DemoReactor()}


def load() -> list[dict]:
    return json.loads(QUEUE.read_text()) if QUEUE.exists() else []


def save(q: list[dict]) -> None:
    QUEUE.write_text(json.dumps(q, indent=2))


def approve(exp_id: str, by: str) -> None:
    q = load()
    for item in q:
        if item["id"] == exp_id and item["status"] == "pending":
            item.update(status="approved", approved_by={"name": by, "ts": time.time()})
    save(q)


def run_once() -> list[dict]:
    q = load()
    done = []
    for item in q:
        if item["status"] != "approved" or not item.get("approved_by"):
            continue
        inst = INSTRUMENTS[item["instrument"]]
        item["status"] = "running"
        save(q)
        inst.connect()
        res = inst.run(item["params"])
        inst.disconnect()
        item["status"] = "done" if res.ok else "failed"
        item["result"] = res.data if res.ok else {"error": res.error}
        record(inst.name, item["params"], item["result"], exp_id=item["id"], approved_by=item["approved_by"])
        done.append(item)
    save(q)
    return done


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--approve", metavar="EXP_ID")
    ap.add_argument("--by", default="")
    a = ap.parse_args()
    if a.approve:
        if not a.by:
            sys.exit("--by <name> required for approval")
        approve(a.approve, a.by)
        print("approved", a.approve)
    else:
        for item in run_once():
            print(item["id"], item["status"], item.get("result"))
