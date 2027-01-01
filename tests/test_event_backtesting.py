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
