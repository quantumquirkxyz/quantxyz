from project import at_the_money_price


def test_price_is_positive():
    assert at_the_money_price() > 0.0
