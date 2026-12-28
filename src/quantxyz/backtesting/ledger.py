"""Research-only order and fill reconciliation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    order_id: str
    notional: float


@dataclass(frozen=True)
class Fill:
    order_id: str
    filled_notional: float
    fee: float = 0.0


def reconcile_orders_and_fills(orders: tuple[Order, ...], fills: tuple[Fill, ...]) -> None:
    """Validate that every order has exactly one non-negative fill."""
    order_ids = [order.order_id for order in orders]
    if len(order_ids) != len(set(order_ids)) or any(not value for value in order_ids):
        raise ValueError("order identifiers must be unique and non-empty")
    if any(order.notional < 0 for order in orders):
        raise ValueError("order notional must be non-negative")
    fill_ids = [fill.order_id for fill in fills]
    if len(fill_ids) != len(set(fill_ids)):
        raise ValueError("fill identifiers must be unique per order")
    if set(fill_ids) != set(order_ids):
        raise ValueError("orders and fills are not reconciled")
    if any(fill.filled_notional < 0 or fill.fee < 0 for fill in fills):
        raise ValueError("fill notional and fee must be non-negative")
    for order, fill in zip(orders, fills):
        if fill.filled_notional > order.notional:
            raise ValueError("fill exceeds order notional")
