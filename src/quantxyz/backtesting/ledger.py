"""Research-only order, fill, and cost reconciliation.

The ledger is an accounting and validation primitive for replayed research
events. It never submits orders, manages credentials, or represents a live
execution venue.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Literal

Side = Literal["buy", "sell"]


@dataclass(frozen=True)
class Order:
    """An order intent recorded by a research backtest."""

    order_id: str
    timestamp: datetime
    side: Side
    quantity: float


@dataclass(frozen=True)
class Fill:
    """A simulated execution associated with an order intent."""

    fill_id: str
    order_id: str
    timestamp: datetime
    side: Side
    quantity: float
    price: float


@dataclass(frozen=True)
class LedgerReconciliation:
    """Deterministic findings produced by :meth:`EventLedger.reconcile`."""

    missing_fill_order_ids: tuple[str, ...]
    unknown_fill_order_ids: tuple[str, ...]
    overfilled_order_ids: tuple[str, ...]
    invalid_temporal_order_ids: tuple[str, ...]
    missing_cost_fill_ids: tuple[str, ...]
    unknown_cost_fill_ids: tuple[str, ...]

    @property
    def valid(self) -> bool:
        """Whether all filled events and cost records are aligned and valid."""
        return not any(
            (
                self.unknown_fill_order_ids,
                self.overfilled_order_ids,
                self.invalid_temporal_order_ids,
                self.missing_cost_fill_ids,
                self.unknown_cost_fill_ids,
            )
        )


@dataclass(frozen=True)
class LedgerSummary:
    """Reconciled notional and cost totals."""

    filled_quantity: float
    filled_notional: float
    total_cost: float
    net_cash_flow: float


class EventLedger:
    """Validate and summarize replayed orders, fills, and per-fill costs.

    An order without a fill is reported as ``missing_fill_order_ids`` because
    an unfilled order is a legitimate research outcome. Unknown fills,
    overfills, temporal violations, and cost misalignment are invalid.
    """

    def __init__(
        self,
        orders: tuple[Order, ...] | list[Order],
        fills: tuple[Fill, ...] | list[Fill],
        costs: Mapping[str, float],
    ) -> None:
        self.orders = tuple(orders)
        self.fills = tuple(fills)
        self.costs = dict(costs)
        self._validate_records()

    def reconcile(self) -> LedgerReconciliation:
        """Return alignment findings without mutating or submitting anything."""
        order_by_id = {order.order_id: order for order in self.orders}
        fills_by_order: dict[str, float] = {order_id: 0.0 for order_id in order_by_id}
        unknown_orders: set[str] = set()
        overfilled: set[str] = set()
        temporal: set[str] = set()

        for fill in self.fills:
            order = order_by_id.get(fill.order_id)
            if order is None:
                unknown_orders.add(fill.order_id)
                continue
            fills_by_order[fill.order_id] += fill.quantity
            if fills_by_order[fill.order_id] > order.quantity + 1e-12:
                overfilled.add(fill.order_id)
            if fill.timestamp < order.timestamp or fill.side != order.side:
                temporal.add(fill.order_id)

        missing = tuple(
            sorted(order_id for order_id, quantity in fills_by_order.items() if quantity == 0.0)
        )
        fill_ids = {fill.fill_id for fill in self.fills}
        return LedgerReconciliation(
            missing_fill_order_ids=missing,
            unknown_fill_order_ids=tuple(sorted(unknown_orders)),
            overfilled_order_ids=tuple(sorted(overfilled)),
            invalid_temporal_order_ids=tuple(sorted(temporal)),
            missing_cost_fill_ids=tuple(sorted(fill_ids - self.costs.keys())),
            unknown_cost_fill_ids=tuple(sorted(self.costs.keys() - fill_ids)),
        )

    def validate(self) -> LedgerReconciliation:
        """Validate the ledger, raising ``ValueError`` for invalid alignment."""
        reconciliation = self.reconcile()
        if not reconciliation.valid:
            raise ValueError(f"invalid event ledger reconciliation: {reconciliation}")
        return reconciliation

    def summarize(self) -> LedgerSummary:
        """Return filled notional, costs, and signed net cash flow.

        Buys are cash outflows and sells are cash inflows. Costs are always
        treated as outflows. The ledger must validate before summarization.
        """
        self.validate()
        fills_by_id = {fill.fill_id: fill for fill in self.fills}
        filled_notional = sum(fill.quantity * fill.price for fill in self.fills)
        net_cash_flow = sum(
            (1.0 if fill.side == "sell" else -1.0) * fill.quantity * fill.price
            for fill in self.fills
        ) - sum(self.costs.values())
        return LedgerSummary(
            filled_quantity=sum(fill.quantity for fill in fills_by_id.values()),
            filled_notional=filled_notional,
            total_cost=sum(self.costs.values()),
            net_cash_flow=net_cash_flow,
        )

    def _validate_records(self) -> None:
        order_ids = [order.order_id for order in self.orders]
        fill_ids = [fill.fill_id for fill in self.fills]
        if len(order_ids) != len(set(order_ids)):
            raise ValueError("order IDs must be unique")
        if len(fill_ids) != len(set(fill_ids)):
            raise ValueError("fill IDs must be unique")
        for order in self.orders:
            if not order.order_id or order.quantity <= 0:
                raise ValueError("orders require non-empty IDs and positive quantities")
            if order.side not in ("buy", "sell"):
                raise ValueError("order side must be 'buy' or 'sell'")
        for fill in self.fills:
            if not fill.fill_id or not fill.order_id or fill.quantity <= 0 or fill.price <= 0:
                raise ValueError("fills require IDs, positive quantities, and positive prices")
            if fill.side not in ("buy", "sell"):
                raise ValueError("fill side must be 'buy' or 'sell'")
        if any(value < 0 for value in self.costs.values()):
            raise ValueError("costs must be non-negative")
