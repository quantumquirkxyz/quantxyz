from datetime import UTC, datetime, timedelta

import pytest

from quantxyz.backtesting import EventBacktestEngine, KillSwitch, MarketEvent, ResearchOrder
from quantxyz.crypto.amm import lp_path_pnl
from quantxyz.data_engineering.contracts import MarketEvent as DataEvent
from quantxyz.data_engineering.contracts import deterministic_dataset_hash
from quantxyz.data_engineering.pipeline import point_in_time_snapshot
from quantxyz.portfolio.covariance import sample_covariance

TS = datetime(2027, 1, 1, tzinfo=UTC)


def test_market_event_liquidity_is_shared_across_orders() -> None:
    result = EventBacktestEngine().run(
        [MarketEvent(TS, 100.0, available_quantity=1.0)],
        [ResearchOrder("a", TS, "buy", 1.0), ResearchOrder("b", TS, "buy", 1.0)],
    )
    assert sum(fill.quantity for fill in result.fills) == pytest.approx(1.0)
    assert result.unfilled_order_ids == ("b",)


def test_max_loss_uses_initial_equity_baseline() -> None:
    result = EventBacktestEngine(
        initial_cash=100.0,
        fee_bps=0.0,
        kill_switch=KillSwitch(max_loss=5.0),
    ).run(
        [MarketEvent(TS, 100.0), MarketEvent(TS + timedelta(seconds=1), 90.0)],
        [ResearchOrder("buy", TS, "buy", 1.0)],
    )
    assert result.stop_reason == "max_loss"


def test_observability_includes_ingestion_latency() -> None:
    event = DataEvent(
        event_time=TS,
        available_at=TS,
        ingested_at=TS + timedelta(minutes=5),
        source="feed",
        instrument_id="BTC-USD",
        venue="synthetic",
        currency="USD",
        unit="price",
        revision=0,
        value=100.0,
        dataset_hash="raw",
    )
    assert point_in_time_snapshot([event], TS + timedelta(minutes=1)) == []


def test_dataset_hash_is_type_aware_and_mapping_order_independent() -> None:
    first = deterministic_dataset_hash([{"a": 1, "b": "x"}])
    reordered = deterministic_dataset_hash([{"b": "x", "a": 1}])
    different = deterministic_dataset_hash([{"a": "1", "b": "x"}])
    assert first == reordered
    assert first != different


def test_amm_hodl_benchmark_is_zero_at_initial_price() -> None:
    report = lp_path_pnl(1.0, 2.0, [2.0])
    assert report["lp_pnl_vs_hodl_y"] == pytest.approx((0.0,))


def test_one_asset_covariance_is_matrix_shaped() -> None:
    covariance = sample_covariance([[0.01], [0.02], [0.03]])
    assert covariance.shape == (1, 1)
