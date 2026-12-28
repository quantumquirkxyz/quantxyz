"""Deterministic top-of-book and order-flow metrics."""

from __future__ import annotations

from .records import Quote, Trade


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
