"""Base class for every instrument driver.

Rules (see lab/safety.md):
- Every command parameter is validated against `bounds` before anything touches hardware.
- Drivers log every command and result so the ELN can record them.
- `emergency_stop()` must never depend on queue state or an LLM.
"""
from __future__ import annotations

import logging
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

log = logging.getLogger("lab.drivers")


class BoundsError(ValueError):
    """Raised when a parameter is outside the instrument's allowed range."""


@dataclass(frozen=True)
class Bound:
    lo: float
    hi: float
    unit: str = ""

    def check(self, name: str, value: float) -> None:
        if not (self.lo <= value <= self.hi):
            raise BoundsError(f"{name}={value} outside [{self.lo}, {self.hi}] {self.unit}".strip())


@dataclass
class Result:
    ok: bool
    data: dict[str, Any] = field(default_factory=dict)
    error: str | None = None
    started: float = field(default_factory=time.time)
    finished: float | None = None


class Instrument(ABC):
    """Subclass this. Declare `bounds` as {param_name: Bound}."""

    name: str = "instrument"
    bounds: dict[str, Bound] = {}

    # ---- lifecycle -------------------------------------------------------
    @abstractmethod
    def connect(self) -> None: ...

    @abstractmethod
    def disconnect(self) -> None: ...

    @abstractmethod
    def status(self) -> dict[str, Any]:
        """Read-only health snapshot. Must be safe to call at any time."""

    @abstractmethod
    def emergency_stop(self) -> None:
        """Hard stop. No validation, no queue, no LLM."""

    # ---- commands --------------------------------------------------------
    def validate(self, params: dict[str, float]) -> None:
        unknown = set(params) - set(self.bounds)
        if unknown:
            raise BoundsError(f"{self.name}: unknown parameters {sorted(unknown)}")
        for k, v in params.items():
            self.bounds[k].check(k, v)

    def run(self, params: dict[str, float]) -> Result:
        """Validate, then execute. Never override this; implement `_execute`."""
        self.validate(params)
        log.info("%s run %s", self.name, params)
        res = Result(ok=False)
        try:
            res.data = self._execute(params)
            res.ok = True
        except Exception as e:  # noqa: BLE001
            res.error = f"{type(e).__name__}: {e}"
            log.error("%s failed: %s", self.name, res.error)
        res.finished = time.time()
        return res

    @abstractmethod
    def _execute(self, params: dict[str, float]) -> dict[str, Any]: ...
