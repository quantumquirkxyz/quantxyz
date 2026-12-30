from quantxyz.pricing.black_scholes import black_scholes_price


def at_the_money_price():
    return black_scholes_price(100.0, 100.0, 1.0, 0.03, 0.20, "call")
