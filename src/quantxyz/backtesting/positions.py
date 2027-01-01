"""Research portfolio state accounting.

The state is deliberately small and transparent: one net position, cash,
average entry price, realized P&L, and fees. It is not a brokerage ledger.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class PositionSnapshot:
    """Immutable portfolio state after an event."""

    quantity: float
    cash: float
    average_entry_price: float
    realized_pnl: float
    fees: float
    mark_price: float
    equity: float
    peak_equity: float
    drawdown: float | None
    initial_equity: float = 0.0


class PositionState:
    """Track one research instrument under signed fills."""

    def __init__(self, *, initial_cash: float = 0.0) -> None:
        if not isfinite(initial_cash) or initial_cash < 0:
            raise ValueError("initial_cash must be non-negative")
        self.initial_cash = float(initial_cash)
        self.quantity = 0.0
        self.cash = self.initial_cash
        self.average_entry_price = 0.0
        self.realized_pnl = 0.0
        self.fees = 0.0
        self._peak_equity = self.initial_cash

    def apply_fill(self, *, side: str, quantity: float, price: float, fee: float = 0.0) -> None:
        """Apply a fill and update cash, inventory, and realized P&L."""
        if side not in ("buy", "sell"):
            raise ValueError("side must be 'buy' or 'sell'")
        if (
            not isfinite(quantity)
            or not isfinite(price)
            or not isfinite(fee)
            or quantity <= 0
            or price <= 0
            or fee < 0
        ):
            raise ValueError("quantity and price must be positive; fee non-negative")
        signed = quantity if side == "buy" else -quantity
        old_quantity = self.quantity
        new_quantity = old_quantity + signed
        self.realized_pnl += self._realize(old_quantity, signed, price)
        if old_quantity == 0 or old_quantity * new_quantity < 0:
            self.average_entry_price = price if new_quantity != 0 else 0.0
        elif old_quantity * signed > 0:
            total = abs(old_quantity) * self.average_entry_price + quantity * price
            self.average_entry_price = total / abs(new_quantity)
        elif new_quantity == 0:
            self.average_entry_price = 0.0
        self.quantity = new_quantity
        self.cash += -signed * price - fee
        self.fees += fee

    def snapshot(self, mark_price: float) -> PositionSnapshot:
        """Return marked-to-market equity and drawdown."""
        if not isfinite(mark_price) or mark_price <= 0:
            raise ValueError("mark_price must be positive")
        equity = self.cash + self.quantity * mark_price
        self._peak_equity = max(self._peak_equity, equity)
        # A percentage drawdown has no meaningful denominator when the peak
        # equity is non-positive; expose that state instead of returning 0.
        drawdown = (
            (self._peak_equity - equity) / self._peak_equity if self._peak_equity > 0 else None
        )
        return PositionSnapshot(
            quantity=self.quantity,
            cash=self.cash,
            average_entry_price=self.average_entry_price,
            realized_pnl=self.realized_pnl,
            fees=self.fees,
            mark_price=mark_price,
            equity=equity,
            peak_equity=self._peak_equity,
            drawdown=drawdown,
            initial_equity=self.initial_cash,
        )

    def _realize(self, old_quantity: float, signed: float, price: float) -> float:
        if old_quantity == 0 or old_quantity * signed > 0:
            return 0.0
        closing = min(abs(old_quantity), abs(signed))
        direction = 1.0 if old_quantity > 0 else -1.0
        return closing * (price - self.average_entry_price) * direction
