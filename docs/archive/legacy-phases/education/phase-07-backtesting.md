# Phase 7 — Backtesting, Execution, Crypto and DeFi

## Event-driven accounting

An order is an intent; a fill is an execution event. A ledger must preserve IDs, timestamps, side, quantity and price, reject duplicate identifiers and detect overfills, unknown references and invalid quantities. An unfilled order is a valid research outcome, not evidence of execution.

Signed cash flow for a fill is

[
Delta cash=-s,q,p-\text{fees},
]

where (s=+1) for buy and (s=-1) for sell under this convention. The sign convention must remain consistent with positions and P&L.

## Backtest protocol

A credible backtest declares the signal timestamp, order-generation delay, fill model, spread/slippage, fees, latency, capacity, borrow/funding and rejected orders. It uses walk-forward or another leakage-safe evaluation and reports the full distribution of outcomes, not only a Sharpe ratio.

## Crypto and DeFi boundaries

Protocol risk metadata should distinguish custody, liquidation, oracle, smart-contract, bridge, governance and liquidity risks. On-chain data requires chain, contract address, block number, timestamp, RPC/indexer source and query version. No private keys, live credentials or live order submission belong in this research branch.

## Competence check

Explain why a bar-close backtest can overstate performance when the signal uses the same close at which it is filled.
