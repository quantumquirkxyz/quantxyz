# Empirical validation protocol

Status: protocol and contracts implemented; no out-of-sample claim is made by
the repository until a real dataset, an approved study specification, and a
reviewed artifact exist.

## Readiness boundary

The repository can now record provenance and classify evidence, but it does
not contain an authorized market dataset or a completed OOS study. The
following items remain mandatory before an empirical claim:

1. freeze the hypothesis, estimand, universe, horizon, and primary metric;
2. identify a point-in-time dataset and record its hash and license;
3. define train/validation/test intervals before inspecting test results;
4. document purging and embargo rules for overlapping labels;
5. specify spread, fees, slippage, latency, funding/borrow, and capacity;
6. run stress tests and record failed experiments;
7. control multiple testing and preserve all generated artifacts;
8. obtain an independent reproduction before calling evidence independently
   reproduced.

## Evidence levels

| Level | Meaning | Permitted conclusion |
| --- | --- | --- |
| theoretical | Mathematical derivation or hypothesis | A model implication, not performance |
| synthetic | Controlled generated data | Correctness or mechanism checks |
| in_sample | Fit/evaluation on development data | Conditional descriptive result |
| validation | Pre-declared validation interval | Model-selection evidence only |
| out_of_sample | Untouched test interval | OOS result under stated costs |
| walk_forward | Repeated time-ordered OOS windows | Regime-aware robustness evidence |
| independently_reproduced | Separate implementation or operator | Stronger reproducibility evidence |

The level is metadata, not a quality score. A walk-forward result can still be
invalid because of leakage, unrealistic costs, data snooping, or weak power.

## Statistical and economic checks

The study record must report the primary metric, uncertainty or resampling
method, number of trials considered, multiple-testing control, turnover,
capacity, drawdown, tail behavior, and sensitivity to costs. Sharpe ratios and
prediction metrics must be interpreted with their sampling uncertainty and
dependence assumptions; they are not proof of future profitability.

## Contract boundary

`quantxyz.experiments.ValidationArtifact` validates the minimum provenance and
control metadata. It intentionally does not run a backtest, fetch data, or
certify significance. The existing `ExperimentContract` remains the richer
study specification for executable experiments; this artifact is the compact
evidence layer that can be attached to outputs from different experiment
implementations.
