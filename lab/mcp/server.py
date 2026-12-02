"""MCP server exposing lab instruments read-only, plus a queue-only `propose`.

Requires: pip install "mcp[cli]"
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lab.drivers.demo_instrument import DemoReactor  # noqa: E402
from lab.eln.eln import recent  # noqa: E402

QUEUE = ROOT / "lab" / "orchestration" / "state" / "queue.json"
INSTRUMENTS = {"demo_reactor": DemoReactor()}

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:  # pragma: no cover
    sys.exit('mcp SDK missing: pip install "mcp[cli]"')

mcp = FastMCP("lab")


@mcp.tool()
def status(instrument: str) -> dict:
    """Read-only health snapshot of an instrument."""
    return INSTRUMENTS[instrument].status()


@mcp.tool()
def bounds(instrument: str) -> dict:
    """Allowed parameter ranges for an instrument."""
    return {k: {"lo": b.lo, "hi": b.hi, "unit": b.unit} for k, b in INSTRUMENTS[instrument].bounds.items()}


@mcp.tool()
def recent_entries(n: int = 10) -> list[dict]:
    """Most recent ELN entries."""
    return recent(n)


@mcp.tool()
def propose(instrument: str, params: dict, reason: str) -> dict:
    """Add a PENDING experiment to the queue. Does not execute anything."""
    INSTRUMENTS[instrument].validate(params)  # reject out-of-bounds early
    QUEUE.parent.mkdir(parents=True, exist_ok=True)
    q = json.loads(QUEUE.read_text()) if QUEUE.exists() else []
    item = {
        "id": f"exp-{int(time.time())}",
        "instrument": instrument,
        "params": params,
        "reason": reason,
        "status": "pending",
        "approved_by": None,
        "created": time.time(),
    }
    q.append(item)
    QUEUE.write_text(json.dumps(q, indent=2))
    return item


if __name__ == "__main__":
    mcp.run()
