import pytest

from quantxyz.crypto.amm import lp_path_pnl


def test_lp_path_separates_inventory_value_and_fees() -> None:
    report = lp_path_pnl(100.0, 100.0, [1.0, 4.0], [0.0, 10.0])

    assert report["pool_value_y"][0] == pytest.approx(200.0)
    assert report["cumulative_fee_income_y"] == pytest.approx((0.0, 10.0))
    assert report["lp_pnl_vs_hodl_y"][1] == pytest.approx(-90.0)


def test_lp_path_rejects_misaligned_cash_flows() -> None:
    with pytest.raises(ValueError, match="align"):
        lp_path_pnl(100.0, 100.0, [1.0, 2.0], [1.0])
