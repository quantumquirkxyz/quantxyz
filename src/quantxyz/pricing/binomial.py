"""Cox--Ross--Rubinstein European option pricing."""

from __future__ import annotations

from math import exp, sqrt


def crr_european_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    steps: int,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Price a European option with a recombining CRR tree.

    The tree uses risk-neutral probability
    ``p = (exp((r-q)dt) - d) / (u-d)`` and discounts terminal payoffs.
    ``steps`` controls the time discretisation; it is not a calibration knob.
    """
    if spot <= 0 or strike <= 0 or maturity <= 0 or volatility <= 0:
        raise ValueError("spot, strike, maturity, and volatility must be positive")
    if rate < 0 and dividend_yield < 0:
        raise ValueError("rate and dividend_yield cannot both be negative")
    if steps < 1:
        raise ValueError("steps must be at least one")
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")

    dt = maturity / steps
    up = exp(volatility * sqrt(dt))
    down = 1.0 / up
    growth = exp((rate - dividend_yield) * dt)
    probability = (growth - down) / (up - down)
    if not 0.0 <= probability <= 1.0:
        raise ValueError("CRR parameters produce an invalid risk-neutral probability")

    terminal: list[float] = []
    for down_moves in range(steps + 1):
        terminal_spot = spot * up ** (steps - down_moves) * down**down_moves
        payoff = max(terminal_spot - strike, 0.0)
        if option == "put":
            payoff = max(strike - terminal_spot, 0.0)
        terminal.append(payoff)

    discount = exp(-rate * dt)
    for level in range(steps, 0, -1):
        for index in range(level):
            terminal[index] = discount * (
                probability * terminal[index] + (1.0 - probability) * terminal[index + 1]
            )
    return terminal[0]
