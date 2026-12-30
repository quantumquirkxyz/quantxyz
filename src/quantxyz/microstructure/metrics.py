"""Deterministic top-of-book and order-flow metrics."""

from __future__ import annotations

from .records import Quote, Trade


def effective_spread(trade: Trade, midpoint: float) -> float:
    """Return the signed round-trip spread proxy in quote-currency units.

    A buyer-initiated trade above the midpoint and a seller-initiated trade
    below it both have positive effective spread.  The result is twice the
    one-way distance because the conventional effective spread is
    ``2 * |trade_price - midpoint|``.
    """

    if midpoint <= 0:
        raise ValueError("midpoint must be positive")
    return 2.0 * abs(trade.price - midpoint)


def realized_spread(trade: Trade, midpoint_after: float) -> float:
    """Return the signed realized spread after a trade.

    ``2 * sign * (trade price - later midpoint)`` uses ``sign=+1`` for a buy
    and ``-1`` for a sell.  Positive values indicate price improvement for
    the liquidity provider; negative values indicate adverse selection.
    """

    if midpoint_after <= 0:
        raise ValueError("midpoint_after must be positive")
    sign = 1.0 if trade.side == "buy" else -1.0
    return 2.0 * sign * (trade.price - midpoint_after)


def depth_weighted_vwap(
    levels: tuple[tuple[float, float], ...], quantity: float
) -> tuple[float, float]:
    """Consume displayed levels and return ``(filled_quantity, VWAP)``.

    Levels must be ordered from executable to less executable.  Partial
    filling is explicit: if available depth is smaller than ``quantity``, the
    returned quantity is smaller and no unfilled volume is fabricated.
    """

    if quantity <= 0:
        raise ValueError("quantity must be positive")
    filled = 0.0
    notional = 0.0
    for price, size in levels:
        if price <= 0 or size < 0:
            raise ValueError("levels require positive prices and non-negative sizes")
        take = min(size, quantity - filled)
        filled += take
        notional += price * take
        if filled >= quantity:
            break
    if filled == 0:
        raise ValueError("no displayed depth available")
    return filled, notional / filled


def mid_price(quote: Quote) -> float:
    """Return the arithmetic midpoint of the best bid and ask."""

    return (quote.bid_price + quote.ask_price) / 2.0


def spread(quote: Quote) -> float:
    """Return the absolute bid-ask spread in quote-currency units."""

    return quote.ask_price - quote.bid_price


def relative_spread(quote: Quote) -> float:
    """Return spread divided by midpoint, a dimensionless measure."""

    midpoint = mid_price(quote)
    return spread(quote) / midpoint


def order_book_imbalance(quote: Quote) -> float:
    """Return normalized top-level depth imbalance in ``[-1, 1]``.

    The metric is ``(bid_size - ask_size) / (bid_size + ask_size)``. It is
    descriptive only and does not imply predictive power or executable edge.
    """

    total_depth = quote.bid_size + quote.ask_size
    return (quote.bid_size - quote.ask_size) / total_depth


def microprice(quote: Quote) -> float:
    """Return the depth-weighted top-of-book price."""

    total_depth = quote.bid_size + quote.ask_size
    return (quote.ask_price * quote.bid_size + quote.bid_price * quote.ask_size) / total_depth


def signed_trade_value(trade: Trade) -> float:
    """Return signed notional, positive for buyer-initiated trades."""

    sign = 1.0 if trade.side == "buy" else -1.0
    return sign * trade.price * trade.quantity
