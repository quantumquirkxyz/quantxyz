"""Small, deterministic execution schedules and cost calculations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ChildOrder:
    """One equal-time-slice child order."""

    slice_number: int
    quantity: float


def twap_schedule(total_quantity: float, slices: int) -> tuple[ChildOrder, ...]:
    """Create an equal-quantity schedule; residual arithmetic is explicit."""

    if total_quantity <= 0 or slices <= 0:
        raise ValueError("total_quantity and slices must be positive")
    child = total_quantity / slices
    return tuple(ChildOrder(index, child) for index in range(1, slices + 1))


def participation_schedule(
    target_quantity: float, market_volumes: tuple[float, ...], participation: float
) -> tuple[ChildOrder, ...]:
    """Allocate at most a fixed participation rate of each period's volume."""

    if target_quantity <= 0 or not 0 < participation <= 1:
        raise ValueError("target_quantity must be positive and participation must be in (0, 1]")
    orders: list[ChildOrder] = []
    remaining = target_quantity
    for index, volume in enumerate(market_volumes, start=1):
        if volume < 0:
            raise ValueError("market volumes cannot be negative")
        child = min(remaining, participation * volume)
        if child > 0:
            orders.append(ChildOrder(index, child))
            remaining -= child
        if remaining <= 0:
            break
    return tuple(orders)


def implementation_shortfall(
    benchmark_price: float, execution_prices: tuple[float, ...], quantities: tuple[float, ...]
) -> float:
    """Return buy-side shortfall per filled unit versus a decision price."""

    if benchmark_price <= 0 or len(execution_prices) != len(quantities):
        raise ValueError("benchmark must be positive and input lengths must match")
    total_quantity = sum(quantities)
    if total_quantity <= 0 or any(
        price <= 0 or quantity <= 0
        for price, quantity in zip(execution_prices, quantities, strict=True)
    ):
        raise ValueError("prices and quantities must be positive")
    executed_notional = sum(
        price * quantity for price, quantity in zip(execution_prices, quantities, strict=True)
    )
    return executed_notional / total_quantity - benchmark_price
