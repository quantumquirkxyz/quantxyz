"""Focused tests for Track 05 decimal-subtrack primitives."""

from datetime import UTC, datetime

import pytest

from quantxyz.microstructure import Quote, Trade, depth_weighted_vwap, effective_spread
from quantxyz.microstructure.execution import (
    implementation_shortfall,
    participation_schedule,
    twap_schedule,
)
from quantxyz.microstructure.order_flow import order_flow_imbalance, summarize_flow


def _quote(sequence: int, bid: float, ask: float, bid_size: float, ask_size: float) -> Quote:
    return Quote(
        datetime(2027, 1, 1, tzinfo=UTC),
        sequence,
        "synthetic",
        "ABC-USD",
        bid,
        ask,
        bid_size,
        ask_size,
    )


def _trade(side: str, quantity: float, price: float = 101.0) -> Trade:
    return Trade(datetime(2027, 1, 1, tzinfo=UTC), 1, "synthetic", "ABC-USD", price, quantity, side)  # type: ignore[arg-type]


def test_depth_vwap_is_partial_fill_safe() -> None:
    filled, vwap = depth_weighted_vwap(((100.0, 2.0), (101.0, 3.0)), 7.0)
    assert filled == pytest.approx(5.0)
    assert vwap == pytest.approx(100.6)


def test_order_flow_summary_and_effective_spread() -> None:
    summary = summarize_flow((_trade("buy", 2.0), _trade("sell", 1.0)))
    assert summary.signed_volume == pytest.approx(1.0)
    assert summary.imbalance == pytest.approx(1 / 3)
    assert effective_spread(_trade("buy", 1.0, 101.0), 100.0) == pytest.approx(2.0)


def test_ofi_price_improvement_and_ask_reduction() -> None:
    previous = _quote(1, 99.0, 101.0, 2.0, 4.0)
    current = _quote(2, 100.0, 101.0, 3.0, 5.0)
    assert order_flow_imbalance(previous, current) == pytest.approx(2.0)


def test_execution_schedules_and_shortfall() -> None:
    assert [child.quantity for child in twap_schedule(12.0, 4)] == [3.0] * 4
    assert [child.quantity for child in participation_schedule(10.0, (8.0, 12.0, 20.0), 0.25)] == [
        2.0,
        3.0,
        5.0,
    ]
    assert implementation_shortfall(100.0, (101.0, 102.0), (2.0, 3.0)) == pytest.approx(1.6)


@pytest.mark.parametrize("quantity,slices", [(0.0, 2), (1.0, 0)])
def test_schedule_rejects_invalid_inputs(quantity: float, slices: int) -> None:
    with pytest.raises(ValueError):
        twap_schedule(quantity, slices)
