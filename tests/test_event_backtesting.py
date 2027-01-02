from datetime import UTC, datetime, timedelta

import pytest

from quantxyz.backtesting import (
    EventBacktestEngine,
    KillSwitch,
    MarketEvent,
    ResearchOrder,
    collect_walk_forward_scores,
    walk_forward_windows,
)
from quantxyz.backtesting.fills import simulate_fill

TS = datetime(2027, 1, 1, tzinfo=UTC)


def test_latency_and_partial_fill_are_explicit() -> None:
    result = EventBacktestEngine(initial_cash=1_000.0, fee_bps=10.0).run(
        events=[
            MarketEvent(TS + timedelta(seconds=1), 100.0, 2.0),
            MarketEvent(TS + timedelta(seconds=2), 101.0, 1.0),
        ],
        orders=[ResearchOrder("o-1", TS, "buy", 3.0, latency=timedelta(seconds=1))],
    )

    assert [fill.quantity for fill in result.fills] == [2.0, 1.0]
    assert result.unfilled_order_ids == ()
    assert result.final_snapshot is not None
    assert result.final_snapshot.quantity == pytest.approx(3.0)
    assert result.final_snapshot.fees == pytest.approx(0.301)


def test_limit_order_and_unfilled_order() -> None:
    result = EventBacktestEngine().run(
        events=[MarketEvent(TS, 110.0, 5.0)],
        orders=[
            ResearchOrder("buy", TS, "buy", 1.0, order_type="limit", limit_price=100.0),
            ResearchOrder("sell", TS, "sell", 1.0),
        ],
    )

    assert len(result.fills) == 1
    assert result.fills[0].order_id == "sell"
    assert result.unfilled_order_ids == ("buy",)


def test_fill_ids_are_unique_for_same_timestamp_events() -> None:
    result = EventBacktestEngine().run(
        events=[
            MarketEvent(TS, 100.0, available_quantity=0.5),
            MarketEvent(TS, 101.0, available_quantity=0.5),
        ],
        orders=[ResearchOrder("order", TS, "buy", 1.0)],
    )
    assert len(result.fills) == 2
    assert len({fill.fill_id for fill in result.fills}) == 2


def test_same_timestamp_events_follow_explicit_sequence_not_price() -> None:
    result = EventBacktestEngine().run(
        events=[
            MarketEvent(TS, 200.0, available_quantity=0.5, sequence=1),
            MarketEvent(TS, 100.0, available_quantity=0.5, sequence=0),
        ],
        orders=[ResearchOrder("order", TS, "buy", 1.0)],
    )
    assert [fill.price for fill in result.fills] == [100.0, 200.0]


def test_duplicate_event_sequences_are_rejected_within_timestamp() -> None:
    with pytest.raises(ValueError, match="unique within each timestamp"):
        EventBacktestEngine().run(
            events=[
                MarketEvent(TS, 100.0, sequence=0),
                MarketEvent(TS, 101.0, sequence=0),
            ],
            orders=[ResearchOrder("order", TS, "buy", 2.0)],
        )


def test_mixed_event_sequence_modes_are_rejected_within_timestamp() -> None:
    with pytest.raises(ValueError, match="either explicit or implicit"):
        EventBacktestEngine().run(
            events=[MarketEvent(TS, 100.0), MarketEvent(TS, 101.0, sequence=1)],
            orders=[ResearchOrder("order", TS, "buy", 2.0)],
        )


def test_direct_fill_requires_explicit_event_identity() -> None:
    event = MarketEvent(TS, 100.0, available_quantity=1.0)
    order = ResearchOrder("direct", TS, "buy", 1.0)

    with pytest.raises(ValueError, match="fill identity"):
        simulate_fill(order, event, remaining_quantity=1.0)


def test_scarce_liquidity_uses_explicit_order_priority() -> None:
    result = EventBacktestEngine().run(
        events=[MarketEvent(TS, 100.0, available_quantity=1.0, sequence=0)],
        orders=[
            ResearchOrder("low", TS, "buy", 1.0, priority=1, sequence=0),
            ResearchOrder("high", TS, "buy", 1.0, priority=2, sequence=1),
        ],
    )
    assert [fill.order_id for fill in result.fills] == ["high"]


def test_kill_switch_stops_after_position_limit() -> None:
    result = EventBacktestEngine(
        kill_switch=KillSwitch(max_abs_position=1.0),
    ).run(
        events=[MarketEvent(TS, 100.0, 2.0), MarketEvent(TS + timedelta(seconds=1), 101.0, 2.0)],
        orders=[ResearchOrder("buy", TS, "buy", 2.0)],
    )

    assert result.stop_reason == "max_abs_position"
    assert len(result.snapshots) == 1


def test_walk_forward_windows_are_chronological() -> None:
    windows = tuple(walk_forward_windows(10, train_size=4, test_size=2, step=2))
    assert [(w.train_start, w.train_end, w.test_start, w.test_end) for w in windows] == [
        (0, 4, 4, 6),
        (0, 6, 6, 8),
        (0, 8, 8, 10),
    ]
    scores = collect_walk_forward_scores(
        range(10),
        train_size=4,
        test_size=2,
        score=lambda train, test: sum(test) - sum(train[-2:]),
    )
    assert scores == (4.0, 4.0, 4.0)


def test_backtesting_rejects_non_finite_financial_inputs() -> None:
    with pytest.raises(ValueError):
        EventBacktestEngine(initial_cash=float("nan"))
    with pytest.raises(ValueError):
        MarketEvent(TS, float("inf"))
