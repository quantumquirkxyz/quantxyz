from quantxyz.curves.discount import FlatDiscountCurve


def bond_price(cash_flows, rate):
    curve = FlatDiscountCurve(rate)
    return sum(cash * curve.discount_factor(t) for t, cash in cash_flows)
