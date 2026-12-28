from datetime import UTC, datetime

import pytest

from quantxyz.backtesting import EventLedger, Fill, Order

TS = datetime(2027, 1, 1, tzinfo=UTC)


def test_reconciliation_aligns_partial_fills_and_reports_unfilled_orders() -> None:
    ledger = EventLedger(
        orders=[
            Order("o-1", TS, "buy", 3.0),
            Order("o-2", TS, "sell", 2.0),
        ],
        fills=[Fill("f-1", "o-1", TS, "buy", 1.0, 100.0)],
        costs={"f-1": 0.25},
    )

    reconciliation = ledger.validate()

    assert reconciliation.valid
    assert reconciliation.missing_fill_order_ids == ("o-2",)
    assert reconciliation.unknown_fill_order_ids == ()


def test_missing_fill_is_distinguished_from_unknown_or_overfilled_fill() -> None:
    ledger = EventLedger(
        orders=[Order("o-1", TS, "buy", 1.0)],
        fills=[Fill("f-1", "missing-order", TS, "buy", 1.0, 100.0)],
        costs={"f-1": 0.1},
    )

    reconciliation = ledger.reconcile()

    assert not reconciliation.valid
    assert reconciliation.missing_fill_order_ids == ("o-1",)
    assert reconciliation.unknown_fill_order_ids == ("missing-order",)
    with pytest.raises(ValueError, match="invalid event ledger"):
        ledger.validate()


def test_cost_accounting_is_per_fill_and_signed_by_side() -> None:
    ledger = EventLedger(
        orders=[Order("buy-order", TS, "buy", 2.0), Order("sell-order", TS, "sell", 1.0)],
        fills=[
            Fill("buy-fill", "buy-order", TS, "buy", 2.0, 100.0),
            Fill("sell-fill", "sell-order", TS, "sell", 1.0, 110.0),
        ],
        costs={"buy-fill": 1.0, "sell-fill": 0.5},
    )

    summary = ledger.summarize()

    assert summary.filled_quantity == pytest.approx(3.0)
    assert summary.filled_notional == pytest.approx(310.0)
    assert summary.total_cost == pytest.approx(1.5)
    assert summary.net_cash_flow == pytest.approx(-91.5)


def test_cost_alignment_rejects_missing_and_unknown_fill_costs() -> None:
    ledger = EventLedger(
        orders=[Order("o-1", TS, "buy", 1.0)],
        fills=[Fill("f-1", "o-1", TS, "buy", 1.0, 100.0)],
        costs={"other-fill": 0.5},
    )

    reconciliation = ledger.reconcile()

    assert reconciliation.missing_cost_fill_ids == ("f-1",)
    assert reconciliation.unknown_cost_fill_ids == ("other-fill",)
    with pytest.raises(ValueError):
        ledger.summarize()
