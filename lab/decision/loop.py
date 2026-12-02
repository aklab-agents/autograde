"""Observe -> suggest loop with pluggable strategy.

Replace `RandomStrategy` with a BO strategy (botorch/ax/skopt) for real use.
"""
from __future__ import annotations

import random
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.drivers.base import Bound  # noqa: E402


@dataclass
class Observation:
    params: dict[str, float]
    objective: float


class Strategy(Protocol):
    def suggest(self, history: list[Observation], bounds: dict[str, Bound]) -> dict[str, float]: ...


class RandomStrategy:
    def suggest(self, history, bounds):
        return {k: round(random.uniform(b.lo, b.hi), 3) for k, b in bounds.items()}


@dataclass
class Loop:
    bounds: dict[str, Bound]
    strategy: Strategy
    history: list[Observation] = field(default_factory=list)

    def observe(self, params: dict[str, float], objective: float) -> None:
        self.history.append(Observation(params, objective))

    def suggest(self) -> dict[str, float]:
        return self.strategy.suggest(self.history, self.bounds)

    def best(self) -> Observation | None:
        return max(self.history, key=lambda o: o.objective, default=None)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        from lab.drivers.demo_instrument import DemoReactor
        from lab.eln.eln import record

        r = DemoReactor()
        r.connect()
        loop = Loop(bounds=r.bounds, strategy=RandomStrategy())
        for i in range(10):
            p = loop.suggest()
            res = r.run(p)  # in production this goes through the queue + approval
            if res.ok:
                loop.observe(p, res.data["yield"])
                record(r.name, p, res.data, exp_id=f"demo-{i}")
        b = loop.best()
        print("best:", b.params, "->", b.objective)
