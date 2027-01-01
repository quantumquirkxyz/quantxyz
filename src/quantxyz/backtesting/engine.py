"""Minimal event-driven, research-only backtest engine."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from math import isfinite

from .fills import MarketEvent, SimulatedFill, simulate_fill
from .kill_switch import KillSwitch
from .orders import ResearchOrder
from .positions import PositionSnapshot, PositionState


@dataclass(frozen=True)
class EventBacktestResult:
    """Auditable output of one deterministic simulation run."""

    fills: tuple[SimulatedFill, ...]
    snapshots: tuple[PositionSnapshot, ...]
    unfilled_order_ids: tuple[str, ...]
    stop_reason: str | None

    @property
    def final_snapshot(self) -> PositionSnapshot | None:
        return self.snapshots[-1] if self.snapshots else None


class EventBacktestEngine:
    """Replay market events and fill research orders after explicit latency."""

    def __init__(
        self,
        *,
        initial_cash: float = 0.0,
        fee_bps: float = 0.0,
        kill_switch: KillSwitch | None = None,
    ) -> None:
        if not isfinite(initial_cash) or not isfinite(fee_bps) or initial_cash < 0 or fee_bps < 0:
            raise ValueError("initial_cash and fee_bps must be non-negative")
        self.initial_cash = initial_cash
        self.fee_bps = fee_bps
        self.kill_switch = kill_switch

    def run(
        self,
        events: Iterable[MarketEvent],
        orders: Iterable[ResearchOrder],
    ) -> EventBacktestResult:
        indexed_events = tuple(enumerate(events))
        market = tuple(
            event
            for _, event in sorted(
                indexed_events,
                key=lambda item: (
                    item[1].timestamp,
                    item[1].sequence is None,
                    item[1].sequence if item[1].sequence is not None else item[0],
                ),
            )
        )
        indexed_orders = tuple(enumerate(orders))
        intents = tuple(
            order
            for _, order in sorted(
                indexed_orders,
                key=lambda item: (
                    item[1].activation_time,
                    -item[1].priority,
                    item[1].sequence is None,
                    item[1].sequence if item[1].sequence is not None else item[0],
                ),
            )
        )
        remaining = {order.order_id: order.quantity for order in intents}
        if len(remaining) != len(intents):
            raise ValueError("order IDs must be unique")
        position = PositionState(initial_cash=self.initial_cash)
        fills: list[SimulatedFill] = []
        snapshots: list[PositionSnapshot] = []
        stop_reason: str | None = None

        for event_sequence, event in enumerate(market):
            # An event's liquidity is a shared budget across all eligible orders.
            event_remaining = event.available_quantity
            for order in intents:
                if remaining[order.order_id] <= 0:
                    continue
                fill = simulate_fill(
                    order,
                    event,
                    remaining_quantity=remaining[order.order_id],
                    fee_bps=self.fee_bps,
                    available_quantity=event_remaining,
                    event_sequence=event_sequence,
                )
                if fill is None:
                    continue
                remaining[order.order_id] -= fill.quantity
                event_remaining -= fill.quantity
                position.apply_fill(
                    side=fill.side,
                    quantity=fill.quantity,
                    price=fill.price,
                    fee=fill.fee,
                )
                fills.append(fill)
            snapshot = position.snapshot(event.price)
            snapshots.append(snapshot)
            if self.kill_switch is not None:
                stop_reason = self.kill_switch.reason(snapshot)
                if stop_reason is not None:
                    break

        unfilled = tuple(
            sorted(order_id for order_id, quantity in remaining.items() if quantity > 0)
        )
        return EventBacktestResult(
            fills=tuple(fills),
            snapshots=tuple(snapshots),
            unfilled_order_ids=unfilled,
            stop_reason=stop_reason,
        )
