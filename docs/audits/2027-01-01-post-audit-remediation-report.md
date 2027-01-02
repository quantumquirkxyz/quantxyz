# QuantXYZ post-audit remediation report

Date: 2027-01-01

Repository: `quantumquirkxyz/quantxyz`

Audited `main` head: `5ff965765c22a616713b7f620c416b877eacb511`

## Executive result

The repository passed its existing quality and reproducibility workflows at
the audited `main` head. QX-029, QX-031, and QX-030 were subsequently merged
in controlled order. PR #22 is the final documentary contribution and records
the integration evidence. No GitHub administrative setting was changed.

| Workstream | Deliverable | PR | CI |
| --- | --- | --- | --- |
| QX-029 | Reproducible benchmark runner and artifact protocol | [#19](https://github.com/quantumquirkxyz/quantxyz/pull/19) | quality ✅, reproducibility ✅ |
| QX-030 | Proposed `main` protection contract and verification procedure | [#20](https://github.com/quantumquirkxyz/quantxyz/pull/20) | quality ✅, reproducibility ✅ |
| QX-031 | Validation evidence contract, OOS protocol, data gate, template | [#21](https://github.com/quantumquirkxyz/quantxyz/pull/21) | quality ✅, reproducibility ✅ |

## Controlled integration history

| PR | Merge commit | Result |
| --- | --- | --- |
| #19 | `4e1c93d1c1588a6febbb9b028bec2d4dcb9c5a31` | Post-merge CI passed |
| #21 | `de7083784473ccf996657a3a76858c2146f080db` | Post-merge CI passed |
| #20 | `4268054e7e61370df4b9883af8910ad408f83cf9` | Post-merge CI passed |
| #22 | This report | Pending final merge |

## QX-029 — benchmark infrastructure

The former benchmark performed one timing measurement. The new module records
warmups, repeated elapsed-time samples, traced Python-allocation peaks,
environment metadata, source commit, workload/config hashes, and summary
statistics. Baseline comparison is explicit and classifies results as
informational, suspected regression, confirmed regression, or infrastructure
failure.

The benchmark workflow is scheduled/manual and separate from the merge gate.
This prevents a noisy timing measurement from being treated as a trading
result or an unreviewed merge blocker.

The local smoke run used 20 events, 5 orders, 1 warmup, and 3 repetitions. Its
timing and memory values are environment-specific engineering observations,
not evidence of alpha, capacity, or live performance.

## QX-030 — branch governance

The audit found `main` unprotected, required-check enforcement disabled, and
no repository rulesets. The proposed policy requires pull requests, one
approval, stale-approval dismissal after relevant changes, resolved review
conversations, the existing quality and reproducibility checks, an up-to-date
branch, and prohibition of force-push/deletion.

The policy is documentation only. Applying it requires an authorized GitHub
administrator and a follow-up verification using a disposable test pull
request.

## QX-031 — research readiness

The repository already had a deep executable `ExperimentContract`. The new
`ValidationArtifact` adds a smaller reusable evidence seam for outputs from
different experiment implementations. It requires provenance, finite declared
metrics, point-in-time feature control, and an untouched-test control for
out-of-sample evidence levels.

The protocol and YAML template explicitly require a real point-in-time dataset,
chronological splits, purging/embargo rules, realistic costs, capacity,
multiple-testing control, stress tests, falsification, and artifact
provenance. No market data was downloaded and no OOS performance claim was
made.

## Verification

Baseline verification on `main` head `774eeee8b059c30bc953f2a9e3082213fd16d57d`:

- 627 tests passed;
- Ruff, mypy, lecture/notebook/LaTeX, worked-example, and governance validators passed.

Combined local integration verification on isolated commit
`b6960f2`:

- `uv run make quality`
- 638 tests passed;
- Ruff check and format check passed;
- mypy passed for 151 source files;
- lecture, notebook, LaTeX, worked-example, and governance validators passed.

The three GitHub PR heads also passed both repository workflows after the
release manifest was regenerated for each changed file set.

## Remaining decisions and blockers

1. A maintainer must review and merge the three focused PRs.
2. An authorized administrator must decide whether to apply the proposed
   `main` protection policy.
3. A research owner must approve a dataset, universe, study specification,
   and OOS validation plan before empirical execution.
4. A stable benchmark runner and reviewed baseline/noise policy are required
   before making benchmarks merge-blocking.

Until branch protection is explicitly configured, governance remains
documented but unenforced. Empirical research claims remain pending an
authorized dataset, executed study, and independent evidence.
