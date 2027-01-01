"""Research-only risk-stop predicates.

A kill switch here stops a simulation run. It does not cancel live orders or
connect to any venue.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .positions import PositionSnapshot


@dataclass(frozen=True)
class KillSwitch:
    """Configured limits evaluated against each marked portfolio snapshot."""

    max_drawdown: float | None = None
    max_abs_position: float | None = None
    max_loss: float | None = None

    def __post_init__(self) -> None:
        for name, value in (
            ("max_drawdown", self.max_drawdown),
            ("max_abs_position", self.max_abs_position),
            ("max_loss", self.max_loss),
        ):
            if value is not None and (value < 0 or not math.isfinite(value)):
                raise ValueError(f"{name} must be finite, non-negative, or None")

    def reason(self, snapshot: PositionSnapshot) -> str | None:
        """Return the first breached limit, or None."""
        if (
            self.max_drawdown is not None
            and snapshot.drawdown is not None
            and snapshot.drawdown > self.max_drawdown
        ):
            return "max_drawdown"
        if self.max_abs_position is not None and abs(snapshot.quantity) > self.max_abs_position:
            return "max_abs_position"
        if self.max_loss is not None and snapshot.initial_equity - snapshot.equity > self.max_loss:
            return "max_loss"
        return None
