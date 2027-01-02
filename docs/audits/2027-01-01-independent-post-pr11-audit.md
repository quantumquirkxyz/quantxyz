# Independent Post-PR #11 Audit

Date: 2027-01-01  
Repository: `quantumquirkxyz/quantxyz`  
Verified `main`: `4bd97865c6fb959ecfb6348787a3a2164665adb`

## Executive summary

PR #11 is present on `main` and its principal remediation contracts are
implemented. The repository is a credible research-lab foundation, but it is
not a production trading system and it has not established profitability,
live alpha, statistical significance, or independent empirical validity.

The independent review reproduced the declared local quality gate: 624 tests,
Ruff, mypy, 14 lecture tracks, 73 notebooks, 41 LaTeX sources, the worked
Black--Scholes example, and governance validation all passed in the available
environment.

Two correctness findings remain actionable:

1. duplicate explicit event sequences can create duplicate fill identities;
2. `stress_report` reports a negative `worst_loss` when every scenario is a
   gain.

The first is a backtest auditability defect and the second is a risk-reporting
semantic defect. Both are covered by Issue #12 and the remediation PR created
from this audit. The benchmark and repository governance findings remain
limitations requiring separate operational or administrative work.

## Repository baseline and methodology

Verified facts:

- `main` points to `4bd97865c6fb959ecfb6348787a3a2164665adb`.
- PR #11 is merged with merge commit
  `4bd97865c6fb959ecfb6348787a3a2164665adb`.
- Issue #10 is closed as completed.
- The `main` branch reports `protected: false`; no required status checks are
  configured through the inspected branch endpoint.
- The commit status endpoint for the merge commit returned no published
  statuses. This report therefore does not describe remote CI as verified.

Audit methods:

1. inspected the current implementation, tests, workflows, governance files,
   lockfile, research documentation, and PR #11 metadata;
2. executed `uv run make quality` independently;
3. ran targeted adversarial examples against fill identity and stress loss;
4. reviewed the quantitative contracts against their stated definitions;
5. sampled core portfolio, backtesting, data-engineering, governance, and
   workflow modules rather than claiming a superficial review of every
   notebook and source file.

## Previous findings QX-016 through QX-026

| Finding | Status | Evidence and justification |
|---|---|---|
| QX-016 | RESOLVED | `EventBacktestEngine` sorts by timestamp and explicit sequence/declared input order, with regression coverage. |
| QX-017 | RESOLVED | `historical_var` and `expected_shortfall` are centralized; ES uses fractional tail mass and boundary tests. |
| QX-018 | PARTIALLY_RESOLVED | Core portfolio and backtesting inputs reject non-finite values; this is not a proof that every numerical module has the same policy. |
| QX-019 | RESOLVED | `ResearchEvidence` owns arrays, freezes nested mappings, and returns detached public values. |
| QX-020 | RESOLVED | Governance validation checks duplicate IDs, references, statuses, evidence paths, and promoted blockers. |
| QX-021 | RESOLVED | README, Makefile, and workflows use locked `uv` installation. |
| QX-022 | PARTIALLY_RESOLVED | Engine-generated identities are deterministic, but duplicate explicit event sequences are not rejected; see QX-027. |
| QX-023 | RESOLVED | `dataset_hash` participates in equal-precedence observation conflict detection. |
| QX-024 | PARTIALLY_RESOLVED | Official action references are pinned to verified SHAs and permissions are read-only; remote workflow execution still requires an observed check result. |
| QX-025 | RESOLVED | Post-merge audit addendum records PR #9 and the integration boundary. |
| QX-026 | PARTIALLY_RESOLVED | Governance blocks several overstated states, but promotion remains a registry-level contract rather than an executable capital-allocation gate. |

## New findings

### QX-027 — Duplicate event sequences permit fill-ID collisions

- Category: quantitative correctness / backtesting / auditability
- Severity: High
- Confidence: High
- Affected files: `src/quantxyz/backtesting/engine.py`,
  `src/quantxyz/backtesting/fills.py`
- Evidence: `EventBacktestEngine` passes the enumerated sequence only when an
  event has no explicit sequence. If two same-timestamp events both declare
  `sequence=0`, `simulate_fill` uses the explicit value for both. The
  reproducible probe produced two fills with the same ID:
  `o:2027-01-01T00:00:00+00:00:0`.
- Root cause: explicit sequence is treated as trusted identity without a
  uniqueness invariant per timestamp.
- Impact: downstream ledgers or artifact consumers can overwrite or collapse
  fills, corrupting traceability and potentially changing reconstructed PnL.
- Remediation: reject duplicate explicit event sequences within a timestamp,
  and reject ambiguous mixing of explicit and implicit sequence semantics in a
  timestamp group unless a documented rule is provided.
- Acceptance: duplicate sequences fail before simulation; every returned fill
  ID is unique; tests cover duplicate and mixed chronology inputs.

### QX-028 — Stress report violates non-negative loss semantics

- Category: quantitative correctness / risk reporting
- Severity: Medium
- Confidence: High
- Affected file: `src/quantxyz/portfolio/research_pipeline.py:189-209`
- Evidence: `losses = -scenario_pnl` is returned directly. With weights
  `[0.5, 0.5]` and stress returns `[[0.1, 0.1]]`, the report returns
  `worst_loss=-10.0`.
- Root cause: the report uses signed negative PnL as a loss without applying
  the repository's non-negative loss convention used by VaR and ES.
- Impact: callers may interpret a gain scenario as a negative risk limit or
  compare incompatible risk measures.
- Remediation: define scenario loss as `max(-scenario_pnl, 0)` while retaining
  signed scenario PnL separately.
- Acceptance: all loss outputs are non-negative; all-gain and mixed scenarios
  have explicit tests; documentation states the convention.

### QX-029 — Benchmark is a timing smoke test, not a performance benchmark

- Category: performance / reproducibility
- Severity: Medium
- Confidence: High
- Affected file: `scripts/benchmark_backtesting.py:19-42`
- Evidence: one synthetic workload is timed once with `perf_counter`; the
  output records no memory, warm-up, repetitions, hardware, dependency
  version, or percentile distribution. The engine is nested event/order
  iteration, so scaling is workload-dependent.
- Impact: the result cannot support regression thresholds, capacity claims, or
  cross-machine comparisons.
- Recommendation: retain the current deterministic smoke test, then add a
  separate benchmark protocol with workload matrix, warm-up, repeated samples,
  memory measurement, hardware metadata, and a stored baseline. Do not call
  that protocol production evidence without realistic data.

### QX-030 — Main branch has no enforced protection or required checks

- Category: governance / operational readiness
- Severity: High
- Confidence: High
- Evidence: GitHub branch metadata reports `protected: false` and required
  status-check enforcement `off`.
- Impact: direct pushes or merges without review/checks remain possible.
- Recommendation: owner-configured ruleset requiring pull requests, at least
  one review, successful quality and reproducibility checks, conversation
  resolution, and no force pushes. This report does not modify repository
  settings.

### QX-031 — Empirical validation remains unassessed, not failed

- Category: research validity
- Severity: High
- Confidence: High
- Evidence: the repository contains protocols and synthetic fixtures, but no
  licensed point-in-time market dataset or independent reproduction package.
- Impact: software tests cannot establish economic validity, profitability,
  capacity, or out-of-sample significance.
- Recommendation: follow `docs/remediation/empirical-validation-roadmap.md` and
  classify evidence as theoretical, simulated, historical, out-of-sample, or
  independently reproduced.

## Quantitative assessment

The VaR and ES implementation has explicit finite-sample semantics and passes
the reviewed boundary tests. The portfolio pipeline is explicitly long-only,
fully invested, and charges only the initial rebalance cost; it must not be
confused with a complete execution-cost or financing model. `PositionState` is
documented as a research state tracker, not a brokerage ledger, and does not
enforce cash, margin, borrow, funding, or instrument-level risk budgets.

The backtester models latency, partial fills, shared event liquidity, fees,
limit prices, and a kill switch. It does not model spread, market impact,
funding, borrow, corporate actions, venue-specific matching, or multi-asset
accounting. Those omissions are acceptable for the declared research scope but
block production suitability.

The research code includes walk-forward and purged-validation primitives, but
passing primitives are not evidence that a specific strategy has been selected
without data snooping or multiple-testing bias. No empirical strategy claim was
verified in this audit.

## Architecture assessment

The current repository has a coherent research-lab separation:

- data contracts and point-in-time transformation in
  `src/quantxyz/data_engineering`;
- portfolio and risk primitives in `src/quantxyz/portfolio`;
- event simulation in `src/quantxyz/backtesting`;
- experiment and governance metadata in `src/quantxyz/experiments` and
  `governance`;
- validation and reproducibility tooling in `tools` and `scripts`.

The portfolio research pipeline is a relatively deep module: a small public
interface hides validation, covariance regularization, simplex optimization,
cost accounting, risk reporting, stress analysis, and evidence construction.
The remaining seam risk is that the backtest engine and portfolio pipeline use
different domain models and do not share a common instrument, cash, cost, or
risk-budget contract. That is an architectural limitation for future
integration, not a reason to add an abstraction prematurely.

## Performance assessment

The available benchmark establishes only that a deterministic synthetic run can
execute and report elapsed time. It does not measure memory or establish
scaling. The engine's nested loops imply approximately event-count × eligible
order-count work in the current implementation, but this is an architectural
deduction, not a measured asymptotic claim. Profiling on realistic workloads is
required before optimization.

## Governance, security, and operations

The workflows use read-only `contents` permissions, locked dependencies, and
SHA-pinned official actions. No live credentials or real-money execution were
used. The repository has a kill switch primitive and audit-oriented evidence,
but it lacks enforced branch protection and does not constitute an operational
execution control plane. Main remains research-only until the declared gates
and external evidence are complete.

## Production-readiness matrix

| Dimension | Status | Basis |
|---|---|---|
| Software engineering | READY_WITH_LIMITATIONS | Strong local quality gate; no enforced main protection. |
| Quantitative correctness | READY_WITH_LIMITATIONS | Core contracts tested; QX-027 and QX-028 require remediation. |
| Research validation | NOT_READY | No licensed historical dataset or independent reproduction. |
| Data integrity | READY_WITH_LIMITATIONS | Point-in-time and hashing primitives exist; coverage is fixture-level. |
| Security | READY_WITH_LIMITATIONS | Read-only workflow permissions and pinned actions; repository governance incomplete. |
| Governance | NOT_READY | `main` is unprotected and promotion is not a capital-allocation gate. |
| Operational reliability | NOT_READY | No production reconciliation, monitoring, recovery, or live execution control plane. |
| Performance | NOT_ASSESSED | Current benchmark is a smoke test, not a scalability study. |

## Remediation plan

1. QX-027 and QX-028: implement deterministic identity and non-negative stress
   losses in one focused correctness PR.
2. QX-029: define a benchmark protocol separately from the smoke test; profile
   before changing data structures or adding parallelism.
3. QX-030: owner configures branch protection and required checks.
4. QX-031: obtain authorized data and run a preregistered, cost-aware,
   out-of-sample study with independent reproduction.

## Limitations

This audit did not use restricted market data, live credentials, real-money
execution, or external independent researchers. It did not claim to validate
all 73 notebooks or all 41 LaTeX sources line by line; it used risk-based
sampling and the repository validators. Remote CI was not reported as passing
because the inspected merge commit had no published status entries.
