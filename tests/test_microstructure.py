from datetime import UTC, datetime

import pytest

from quantxyz.microstructure import (
    Quote,
    Trade,
    microprice,
    mid_price,
    order_book_imbalance,
    relative_spread,
    signed_trade_value,
    spread,
    validate_chronological,
)


def quote(
    *, sequence: int = 1, second: int = 0, bid_size: float = 2.0, ask_size: float = 1.0
) -> Quote:
    return Quote(
        event_time=datetime(2027, 1, 1, 12, 0, second, tzinfo=UTC),
        sequence=sequence,
        venue="example",
        instrument="BTC-USDT",
        bid_price=99.0,
        ask_price=101.0,
        bid_size=bid_size,
        ask_size=ask_size,
    )


def test_quote_metrics_are_dimensionally_consistent() -> None:
    snapshot = quote()

    assert mid_price(snapshot) == pytest.approx(100.0)
    assert spread(snapshot) == pytest.approx(2.0)
    assert relative_spread(snapshot) == pytest.approx(0.02)
    assert order_book_imbalance(snapshot) == pytest.approx(1 / 3)
    assert microprice(snapshot) == pytest.approx((101 * 2 + 99) / 3)


def test_imbalance_is_bounded_and_antisymmetric() -> None:
    bid_heavy = quote(bid_size=5.0, ask_size=1.0)
    ask_heavy = quote(bid_size=1.0, ask_size=5.0)

    assert -1.0 <= order_book_imbalance(bid_heavy) <= 1.0
    assert order_book_imbalance(bid_heavy) == pytest.approx(-order_book_imbalance(ask_heavy))


def test_trade_signed_value_respects_side() -> None:
    trade = Trade(
        event_time=datetime(2027, 1, 1, 12, 0, tzinfo=UTC),
        sequence=2,
        venue="example",
        instrument="BTC-USDT",
        price=100.0,
        quantity=0.25,
        side="buy",
    )
    assert signed_trade_value(trade) == pytest.approx(25.0)


@pytest.mark.parametrize(
    "factory",
    [
        lambda: quote().__class__(
            event_time=datetime(2027, 1, 1, 12, 0),
            sequence=1,
            venue="example",
            instrument="BTC-USDT",
            bid_price=99.0,
            ask_price=101.0,
            bid_size=1.0,
            ask_size=1.0,
        ),
        lambda: quote(bid_size=-1.0),
    ],
)
def test_invalid_quotes_are_rejected(factory) -> None:
    with pytest.raises(ValueError):
        factory()


def test_chronological_validation_accepts_ordered_events() -> None:
    validate_chronological([quote(sequence=1, second=0), quote(sequence=2, second=1)])


@pytest.mark.parametrize(
    "events, message",
    [
        ([quote(sequence=2, second=1), quote(sequence=3, second=0)], "event-time"),
        ([quote(sequence=2), quote(sequence=2, second=1)], "sequences"),
    ],
)
def test_chronological_validation_rejects_bad_order(events, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        validate_chronological(events)


def test_crossed_quote_and_naive_timestamp_are_rejected() -> None:
    with pytest.raises(ValueError, match="bid_price"):
        Quote(
            event_time=datetime(2027, 1, 1, 12, 0, tzinfo=UTC),
            sequence=1,
            venue="example",
            instrument="BTC-USDT",
            bid_price=102.0,
            ask_price=101.0,
            bid_size=1.0,
            ask_size=1.0,
        )
