from quantxyz.microstructure.order_book import BookDelta, BookSnapshot
from quantxyz.microstructure.replay import replay, utc_timestamp


def baseline() -> BookSnapshot:
    return BookSnapshot.from_levels(
        utc_timestamp(1),
        10,
        bids=((99.0, 2.0), (98.0, 3.0)),
        asks=((101.0, 1.5), (102.0, 4.0)),
    )


def test_snapshot_delta_reconstruction_is_deterministic() -> None:
    events = [
        baseline(),
        BookDelta(utc_timestamp(2), 11, "bid", 99.5, 1.0),
        BookDelta(utc_timestamp(3), 12, "ask", 101.0, 0.0),
    ]
    first = replay(events)
    second = replay(events)

    assert first.levels == second.levels
    assert first.accepted_events == 3
    assert first.final_view is not None
    assert first.final_view.best_bid is not None
    assert first.final_view.best_bid.price == 99.5
    assert first.final_view.best_ask is not None
    assert first.final_view.best_ask.price == 102.0


def test_duplicate_is_ignored_without_double_application() -> None:
    duplicate = BookDelta(utc_timestamp(2), 11, "bid", 99.5, 1.0)
    result = replay([baseline(), duplicate, duplicate])

    assert result.accepted_events == 2
    assert result.duplicate_events == 1
    assert result.levels["bid"][0] == (99.5, 1.0)


def test_gap_policy_requires_snapshot_before_resuming_deltas() -> None:
    result = replay(
        [
            baseline(),
            BookDelta(utc_timestamp(2), 12, "bid", 99.5, 1.0),
            BookDelta(utc_timestamp(3), 13, "ask", 101.0, 0.0),
            BookSnapshot.from_levels(
                utc_timestamp(4), 20, bids=((98.0, 1.0),), asks=((102.0, 1.0),)
            ),
            BookDelta(utc_timestamp(5), 21, "bid", 99.0, 2.0),
        ],
        gap_policy="skip_until_snapshot",
    )

    assert result.sequence_gaps == ((11, 12), (11, 13))
    assert result.accepted_events == 3
    assert result.final_view is not None
    assert result.final_view.sequence == 21


def test_stale_event_is_not_applied_when_ignored() -> None:
    result = replay(
        [baseline(), BookDelta(utc_timestamp(0), 11, "bid", 100.0, 9.0)],
        stale_policy="ignore",
    )

    assert result.stale_events == 1
    assert result.final_view is not None
    assert result.final_view.best_bid is not None
    assert result.final_view.best_bid.price == 99.0


def test_crossed_book_is_reported_without_being_hidden() -> None:
    result = replay(
        [baseline(), BookDelta(utc_timestamp(2), 11, "bid", 102.0, 1.0)],
        crossed_policy="ignore",
    )

    assert result.crossed_events == 1
    assert result.observations[-1].status == "crossed"
    assert result.final_view is not None
    assert result.final_view.crossed


def test_invalid_policy_is_rejected() -> None:
    try:
        replay([baseline()], gap_policy="invalid")  # type: ignore[arg-type]
    except ValueError as error:
        assert "gap_policy" in str(error)
    else:
        raise AssertionError("invalid policy should fail")
