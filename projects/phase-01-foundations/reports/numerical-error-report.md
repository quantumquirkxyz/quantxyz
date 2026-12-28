# Phase 1 numerical-error and uncertainty report

> Template only. No numerical result is asserted until the execution artifact
> is run and the values are recorded with its environment and configuration.

## Metadata

| Field | Value |
|---|---|
| Artifact ID | `QF-P01-EDU-001` |
| Protocol | `projects/phase-01-foundations/protocol.md` |
| Git commit | `TODO: record commit` |
| Python version | `TODO: record version` |
| NumPy version | `TODO: record version` |
| SciPy version | `TODO: record version` |
| Platform | `TODO: record platform` |
| Seed | `42` |
| Execution command | `python projects/phase-01-foundations/run_demo.py` |

## 1. Monte Carlo error

Target: \(\mathbb{E}[X^2] = 1\) for \(X \sim \mathcal{N}(0,1)\).

| Samples | Estimate | Absolute error | Standard error | Observed slope/remark |
|---:|---:|---:|---:|---|
| 128 | TODO | TODO | TODO | TODO |
| 512 | TODO | TODO | TODO | TODO |
| 2,048 | TODO | TODO | TODO | TODO |
| 8,192 | TODO | TODO | TODO | TODO |

Interpretation must distinguish the observed finite-sample path from the
asymptotic \(O(N^{-1/2})\) Monte Carlo rate. Do not describe one run as a
guarantee.

## 2. Bootstrap uncertainty

| Quantity | Value |
|---|---:|
| Observations | TODO |
| Sample mean | TODO |
| Confidence level | 0.95 |
| Lower percentile bound | TODO |
| Upper percentile bound | TODO |
| Replications | 2,000 |

### Assumptions and limitations

- The demonstration uses iid synthetic observations.
- The interval is a percentile bootstrap interval for the mean.
- Coverage has not been established by this single interval.
- Dependent time-series bootstrap methods are outside this artifact's scope.

## 3. Optimization diagnostics

| Quantity | Value |
|---|---:|
| Solver status | TODO |
| Iterations | TODO |
| Weight sum error | TODO |
| Minimum weight | TODO |
| Objective | TODO |
| Portfolio return component | TODO |
| Portfolio variance component | TODO |

Record whether the non-negativity and unit-sum constraints were satisfied
within the declared tolerance. A solver success flag alone is not sufficient.

## 4. Error classification

| Error source | Evidence or diagnostic | Status |
|---|---|---|
| Statistical sampling error | Monte Carlo standard error and bootstrap variability | TODO |
| Numerical round-off | Residuals, tolerances, and dependency versions | TODO |
| Optimization error | Solver status and constraint residuals | TODO |
| Model/distributional assumption | Synthetic iid normal and declared covariance | TODO |
| Reproducibility error | Byte comparison under identical seed | TODO |

## 5. Reproducibility and unresolved issues

- Reproduction command: `TODO: record command and exit status`.
- JSON output hash: `TODO: record hash if desired`.
- Differences across environments: `TODO: record or state none observed`.
- Known limitations: `TODO: complete after execution`.

## Conclusion

`TODO: classify the artifact as reproduced, reproduced with numerical
differences, or not reproduced. State only what the recorded diagnostics
support. This educational artifact provides no evidence of a market edge.`
