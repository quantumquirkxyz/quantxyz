from datetime import UTC, datetime

import pytest

from quantxyz.backtesting.ledger import EventLedger, Fill, Order

TIMESTAMP = datetime(2027, 1, 1, tzinfo=UTC)


def test_order_fill_reconciliation_passes() -> None:
    ledger = EventLedger(
        orders=[Order("o1", TIMESTAMP, "buy", 100.0)],
        fills=[Fill("f1", "o1", TIMESTAMP, "buy", 99.0, 1.0)],
        costs={"f1": 0.1},
    )
    assert ledger.validate().valid


def test_order_fill_reconciliation_rejects_missing_fill() -> None:
    ledger = EventLedger(
        orders=[Order("o1", TIMESTAMP, "buy", 100.0)],
        fills=[],
        costs={},
    )
    assert ledger.reconcile().missing_fill_order_ids == ("o1",)
    with pytest.raises(ValueError, match="invalid event ledger"):
        ledger.validate()
