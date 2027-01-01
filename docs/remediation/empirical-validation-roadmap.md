# Empirical Validation Roadmap

This document defines the evidence required before a quantxyz research result
can be described as empirically validated. It is a research protocol, not a
claim that the repository currently contains a live trading edge.

| Layer | Required artifact | Current state |
|---|---|---|
| Data provenance | Licensed point-in-time dataset, venue/schema manifest, timezone and corporate-action policy | Not available in this repository |
| Hypothesis | Signed research question, economic mechanism, falsification criteria | Must be authored per study |
| Backtest | Chronological walk-forward run with costs, latency, impact, borrow and capacity | Framework available; study data pending |
| Robustness | Regime, liquidity, parameter and stress analysis | Pending study execution |
| Statistical control | Holdout or multiple-testing correction with uncertainty intervals | Pending study execution |
| Reproduction | Independent environment and machine comparison | Pending study execution |
| Governance | Evidence artifact linked to the relevant curriculum gate | Validator enforced |

## Minimum run contract

Each study should persist:

- immutable input manifest and `dataset_hash`;
- code revision and dependency lockfile;
- model parameters selected before the final holdout;
- gross and net PnL, turnover, drawdown, VaR and ES under the repository's
  documented sign conventions;
- transaction-cost and capacity sensitivity tables; and
- failure cases and explicit reasons the hypothesis could be rejected.

No result should be promoted from `implemented` to `validated` solely because
unit tests pass or because a backtest has positive gross returns.
