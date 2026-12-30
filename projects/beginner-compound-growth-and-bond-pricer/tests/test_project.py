from project import bond_price


def test_zero_rate_price_is_cash_flow_sum():
    assert bond_price([(1.0, 10.0), (2.0, 110.0)], 0.0) == 120.0
