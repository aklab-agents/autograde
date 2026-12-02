"""Dummy instrument for testing the pipeline without hardware."""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.drivers.base import Bound, BoundsError, Instrument  # noqa: E402


class DemoReactor(Instrument):
    name = "demo_reactor"
    bounds = {
        "temperature_c": Bound(20, 120, "C"),
        "time_min": Bound(1, 240, "min"),
        "concentration_mM": Bound(0.1, 50, "mM"),
    }

    def __init__(self) -> None:
        self._connected = False

    def connect(self) -> None:
        self._connected = True

    def disconnect(self) -> None:
        self._connected = False

    def status(self) -> dict[str, Any]:
        return {"connected": self._connected, "temperature_c": 22.0, "state": "idle"}

    def emergency_stop(self) -> None:
        self._connected = False

    def _execute(self, p: dict[str, float]) -> dict[str, Any]:
        # Fake yield surface with an optimum near T=80, t=60, c=10.
        y = (
            math.exp(-((p["temperature_c"] - 80) / 25) ** 2)
            * math.exp(-((p["time_min"] - 60) / 40) ** 2)
            * math.exp(-((p["concentration_mM"] - 10) / 8) ** 2)
        )
        return {"yield": round(100 * y + random.gauss(0, 1.5), 2)}


if __name__ == "__main__":
    r = DemoReactor()
    r.connect()
    print("status:", r.status())
    print("ok run :", r.run({"temperature_c": 80, "time_min": 60, "concentration_mM": 10}))
    try:
        r.run({"temperature_c": 500, "time_min": 60, "concentration_mM": 10})
    except BoundsError as e:
        print("blocked:", e)
