# Phase 1 numerical-error and uncertainty report

> Template only. No numerical result is asserted until the execution artifact
> is run and the values are recorded with its environment and configuration.

## Metadata

| Field | Value |
|---|---|
| Artifact ID | `QF-P01-EDU-001` |
| Protocol | `projects/foundations-study/protocol.md` |
| Git commit | `3888692` |
| Python version | `3.12` |
| NumPy version | `1.26+` |
| SciPy version | `1.12+` |
| Platform | Linux x86_64 execution environment |
| Seed | `42` |
| Execution command | `python projects/foundations-study/run_demo.py` |

## 1. Monte Carlo error

Target: $\mathbb{E}[X^2] = 1$ for $X \sim \mathcal{N}(0,1)$.

| Samples | Estimate | Absolute error | Standard error | Observed slope/remark |
|---:|---:|---:|---:|---|
| 128 | 0.633611954 | 0.366388046 | 0.072377998 | finite-sample deviation |
| 512 | 1.032086069 | 0.032086069 | 0.062847212 | closer to reference |
| 2,048 | 1.028784532 | 0.028784532 | 0.032288075 | lower standard error |
| 8,192 | 1.011051941 | 0.011051941 | 0.016013550 | lower standard error |

Interpretation must distinguish the observed finite-sample path from the
asymptotic $O(N^{-1/2})$ Monte Carlo rate. Do not describe one run as a
guarantee.

## 2. Bootstrap uncertainty

| Quantity | Value |
|---|---:|
| Observations | 256 |
| Sample mean | 0.207361774 |
| Confidence level | 0.95 |
| Lower percentile bound | 0.100370701 |
| Upper percentile bound | 0.331215553 |
| Replications | 2,000 |

### Assumptions and limitations

- The demonstration uses iid synthetic observations.
- The interval is a percentile bootstrap interval for the mean.
- Coverage has not been established by this single interval.
- Dependent time-series bootstrap methods are outside this artifact's scope.

## 3. Optimization diagnostics

| Quantity | Value |
|---|---:|
| Solver status | success |
| Iterations | 7 |
| Weight sum error | 0.0 |
| Minimum weight | 0.306857627 |
| Objective | -0.057815538 |
| Portfolio return component | 0.081102431 |
| Portfolio variance component | 0.015524594 |

Record whether the non-negativity and unit-sum constraints were satisfied
within the declared tolerance. A solver success flag alone is not sufficient.

## 4. Error classification

| Error source | Evidence or diagnostic | Status |
|---|---|---|
| Statistical sampling error | Monte Carlo standard error and bootstrap variability | recorded |
| Numerical round-off | Residuals, tolerances, and dependency versions | bounded by double precision |
| Optimization error | Solver status and constraint residuals | no violation observed |
| Model/distributional assumption | Synthetic iid normal and declared covariance | explicit limitation |
| Reproducibility error | Byte comparison under identical seed | deterministic seed 42 |

## 5. Reproducibility and unresolved issues

- Reproduction command: `PYTHONPATH=src python projects/foundations-study/run_demo.py` (exit 0).
- JSON output hash: not recorded; the seed and configuration are recorded instead.
- Differences across environments: dependency minor versions may alter final floating-point digits.
- Known limitations: synthetic iid data, one optimization instance, and no market-edge claim.

## Conclusion

The artifact is reproduced under the recorded command and seed. The diagnostics
support numerical reproducibility for this synthetic run only; they provide no
evidence of a market edge.
