# Post-PR #9 remediation roadmap

| ID | Scope | Status | Evidence or blocker |
|---|---|---|---|
| QX-016 | Explicit event sequencing and order allocation | Implemented | ADR 0007 and backtesting regressions |
| QX-017 | Formal empirical VaR/ES semantics | Implemented | Centralized risk functions and boundary tests |
| QX-018 | Finite numerical domains | Implemented slice | Public backtesting/risk boundaries covered; broader module audit remains |
| QX-019 | Defensive ResearchEvidence access | Implemented | Detached accessors and mutation tests |
| QX-020 | Registry consistency | Implemented | Duplicate/reference/status/path checks |
| QX-021 | Locked local workflow | Implemented | README and Makefile use `uv sync --locked` |
| QX-022 | Fill identity | Implemented | Sequence required for direct simulation; engine supplies it |
| QX-023 | Dataset identity conflicts | Implemented | Dataset hash participates in observation conflict detection |
| QX-024 | Actions supply chain | Implemented slice | Official action refs pinned to verified commit SHAs |
| QX-025 | Audit traceability | Implemented | PR #9 addendum below |
| QX-026 | Promotion enforcement | Implemented slice | Promoted gates cannot have blockers; missing evidence fails |
| QX-014 | Representative performance benchmark | Baseline available | `make benchmark` records a workload-specific local baseline; cross-machine comparisons remain deferred |
| Empirical research | OOS, costs, impact, multiple testing, independent reproduction | Deferred | No licensed historical market dataset in repository |
| Branch protection | Required PR/review/checks on `main` | Blocked | Requires owner administration permission |

## Research-validation boundary

The software validations above establish contract behavior only. They do not
establish profitability, predictive superiority, capacity, or statistical
significance. Those claims require point-in-time data, preregistered endpoints,
walk-forward evaluation, realistic costs and impact, multiple-testing control,
and independent reproduction.

The required validation package is:

1. point-in-time market data with venue, timezone, corporate-action, and
   survivorship treatment documented;
2. chronological train/validation/test or walk-forward splits with no leakage;
3. explicit spread, fees, slippage, latency, market-impact, borrow, and
   capacity assumptions;
4. preregistered hypotheses and parameters plus a multiple-testing correction
   or independent holdout;
5. regime, liquidity, and stress analysis; and
6. reproduction in a second environment or by an independent reviewer.

Until those artifacts exist, benchmark output is a software-performance
baseline only, and strategy results must not be described as validated live
alpha.
