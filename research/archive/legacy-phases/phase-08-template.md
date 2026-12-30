# Quantitative model card template

Copy this file once per model. Keep the card with the run manifests and update
the version when the model, data, objective, or permitted use changes.

## Identity

- `model_id`:
- `model_version`:
- `source_commit`:
- `configuration_hash`:
- `run_id`:
- `owner`:
- `reviewer`:
- `status`: draft | research_only | reviewed | retired

## Intended and prohibited use

**Intended use:**

**Prohibited use:**

State explicitly whether the output is descriptive, forecasting, ranking,
portfolio construction, or execution-related. A research-only model must not be
described as approved for live trading.

## Mathematical specification

Define inputs (X_t), target (Y_{t+h}), prediction (\hat Y_{t+h}), horizon
(h), and all units. State the estimator or optimization problem, constraints,
regularization, and decision rule. If the model produces a score rather than a
position, document the mapping from score to downstream action separately.

## Data and lineage

- data sources and legal access conditions:
- point-in-time and timezone policy:
- survivorship/corporate-action policy:
- missing-value and outlier policy:
- train/validation/test boundaries:
- data-manifest identifier and digest:
- known data limitations:

## Evaluation

- primary endpoint and unit:
- secondary diagnostics:
- transaction-cost and slippage assumptions, if relevant:
- uncertainty or sensitivity analysis:
- subgroup/regime/venue slices, if relevant:
- negative controls or falsification tests:
- reproduction result and tolerance:

Do not report a single metric without its sample definition and evaluation
procedure. A backtest metric is not evidence of a live edge without a cost,
capacity, execution, and multiple-testing analysis.

## Monitoring and failure modes

- data freshness signal:
- exposure signal:
- drawdown signal:
- reconciliation signal:
- model-input drift signal:
- expected failure modes:
- alert owner and escalation path:
- rollback or decommission procedure:

## Limitations and approvals

- known limitations:
- untested conditions:
- external dependencies:
- unresolved blockers:
- approval evidence:
- last review date:
- next review trigger:

## Evidence links

- protocol:
- configuration:
- data manifest:
- environment snapshot:
- metrics:
- figures/tables:
- incident records:
- decision log:
