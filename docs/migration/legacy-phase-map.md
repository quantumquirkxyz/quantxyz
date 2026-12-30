# Legacy phase migration map

The repository previously presented the curriculum as numbered phases. That
notation is useful for tracing earlier commits and project gates, but it is not
the learner-facing information architecture. New material belongs under the
conceptual lecture tracks in [`lectures/`](../../lectures/README.md), whose
dependencies are declared in [`learning-graph.yaml`](../../lectures/learning-graph.yaml).

This file is the single historical map. Legacy phase documents are archived
under [`docs/archive/legacy-phases/`](../archive/legacy-phases/); they should
not be used as the target for new lessons, notebooks, or research artifacts.

| Legacy identifier | Canonical conceptual track | Main learner entry point | Migration status |
|---|---|---|---|
| Phase 1 | Mathematical foundations | [`lectures/01-mathematical-foundations`](../../lectures/01-mathematical-foundations/README.md) | Canonical track; source material archived |
| Phase 2 | Probability, statistics, and stochastic computation | [`lectures/02-probability-statistics`](../../lectures/02-probability-statistics/README.md) and [`lectures/03-stochastic-calculus`](../../lectures/03-stochastic-calculus/README.md) | Split by conceptual dependency; source material archived |
| Phase 3 | Markets and microstructure | [`lectures/05-market-structure-and-microstructure`](../../lectures/05-market-structure-and-microstructure/README.md) | Canonical track; source material archived |
| Phase 4 | Derivatives and asset pricing | [`lectures/06-derivatives-and-volatility`](../../lectures/06-derivatives-and-volatility/README.md) | Canonical track; source material retained in the active derivatives domain |
| Phase 5 | Econometrics and machine learning | [`lectures/08-econometrics-and-time-series`](../../lectures/08-econometrics-and-time-series/README.md) and [`lectures/09-machine-learning-and-alpha-research`](../../lectures/09-machine-learning-and-alpha-research/README.md) | Canonical tracks; source material archived |
| Phase 6 | Risk and portfolio construction | [`lectures/10-portfolio-risk-and-backtesting`](../../lectures/10-portfolio-risk-and-backtesting/README.md) | Combined with execution and digital-asset risk; source material archived |
| Phase 7 | Execution, backtesting, and digital assets | [`lectures/10-portfolio-risk-and-backtesting`](../../lectures/10-portfolio-risk-and-backtesting/README.md) and [`lectures/11-digital-assets-and-defi-quant`](../../lectures/11-digital-assets-and-defi-quant/README.md) | Combined with risk track; source material archived |
| Phase 8 | Research engineering and publication | [`lectures/12-data-and-research-engineering`](../../lectures/12-data-and-research-engineering/README.md) | Canonical track; source material archived |

## Rules for new work

1. Add theory to the appropriate conceptual track, not to a new `phase-*`
   directory.
2. Add practical notebooks beside the lecture track or link to the canonical
   notebook from [`notebooks/README.md`](../../notebooks/README.md).
3. Use the track name in test, script, and artifact names where a rename is
   appropriate; do not create new `phase01` or `phase-01` identifiers.
4. Keep historical references in this map, release notes, or research records
   when removing them would destroy useful provenance.

The migration preserves historical teaching artifacts through archive moves and
Git rename history without making phase names the active learning interface.
