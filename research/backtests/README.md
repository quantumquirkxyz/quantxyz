# Event-driven research backtesting

This directory documents the bounded Phase 7 engine. It is intentionally
research-only: it does not connect to exchanges, submit orders, manage API
credentials, or claim live-trading performance.

## Scope

The engine replays chronological MarketEvent observations and ResearchOrder
intents:

1. an order is eligible only when event.timestamp is at least
   order.timestamp plus latency;
2. a limit order is eligible only when the event price satisfies its side;
3. fill quantity is q_fill = min(q_remaining, q_available);
4. fee is fee = q_fill * price * fee_bps / 10,000;
5. cash changes by -side_sign * q_fill * price - fee, where side_sign is +1
   for a buy and -1 for a sell;
6. marked equity is E_t = cash_t + position_t * price_t.

Partial fills are first-class events. An unfilled order is reported separately
from an invalid or unknown fill, and EventLedger remains the reconciliation
primitive for a later audit layer.

## Walk-forward protocol

walk_forward_windows emits half-open chronological windows. With train_size=4,
test_size=2, and step=2, a ten-observation sample produces:

- [0:4] -> [4:6]
- [0:6] -> [6:8]
- [0:8] -> [8:10]

A valid study must additionally specify:

- timestamp and timezone convention;
- data manifest and point-in-time guarantees;
- signal-generation and order-generation timestamps;
- latency, spread, slippage, fees, funding, borrow, and market-impact assumptions;
- position and cash constraints;
- calibration and model-selection rules;
- untouched final test data;
- multiple-testing and backtest-overfitting controls;
- reconciliation outputs and failure handling.

## Explicit non-goals

This slice does not implement venue adapters, order-book matching, queue
position, network latency, funding/borrow accrual, corporate actions,
portfolio netting, paper-trading APIs, live execution, or secret management.
Synthetic tests verify accounting invariants; they are not evidence of
profitability or capacity.

## Example

    from datetime import UTC, datetime, timedelta

    from quantxyz.backtesting import EventBacktestEngine, MarketEvent, ResearchOrder

    start = datetime(2027, 1, 1, tzinfo=UTC)
    result = EventBacktestEngine(initial_cash=10_000, fee_bps=5).run(
        events=[MarketEvent(start + timedelta(minutes=i), 100 + i) for i in range(3)],
        orders=[ResearchOrder("o-1", start, "buy", 1, latency=timedelta(minutes=1))],
    )
    print(result.final_snapshot)

Existing backtest protocol requirements remain mandatory: every study must
document event ordering, point-in-time joins, fills, latency, partial fills,
spread, slippage, impact, funding, leverage, risk limits, uncertainty,
capacity, and failure conditions.
