import pytest

from quantxyz.backtesting.ledger import Fill, Order, reconcile_orders_and_fills


def test_order_fill_reconciliation_passes() -> None:
    reconcile_orders_and_fills((Order("o1", 100.0),), (Fill("o1", 99.0, 0.1),))


def test_order_fill_reconciliation_rejects_missing_fill() -> None:
    with pytest.raises(ValueError, match="reconciled"):
        reconcile_orders_and_fills((Order("o1", 100.0),), ())
