# 13 — End-to-end capstone studies

Capstones integrate data engineering, statistical estimation, pricing or
forecasting, risk, execution, and a reproducible paper. A capstone is not a
backtest screenshot: it needs an estimand, a falsification plan, cost model,
model card, independent replay, and a LaTeX manuscript.

## Initial capstone registry

1. **Synthetic execution benchmark** — compare TWAP, VWAP, and a cost-aware
   adaptive schedule under controlled order-flow regimes.
2. **Volatility surface audit** — fit a constrained surface, test static
   arbitrage, and compare local-vol interpolation choices.
3. **DeFi liquidity-risk study** — separate fee income, inventory exposure, and
   loss-versus-rebalancing on a pinned synthetic pool path.

Canonical notebook discovery: [notebooks/README.md](notebooks/README.md).

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [13.1 — options surface delta hedging](13.1-options-surface-delta-hedging/)
- [13.2 — yield curve immunization](13.2-yield-curve-immunization/)
- [13.3 — factor risk parity pipeline](13.3-factor-risk-parity-pipeline/)
- [13.4 — lob impact execution benchmark](13.4-lob-impact-execution-benchmark/)
