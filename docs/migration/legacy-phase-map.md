# Legacy phase migration map

The repository previously presented the curriculum as numbered phases. That
notation is useful for tracing earlier commits and project gates, but it is not
the learner-facing information architecture. New material belongs under the
conceptual lecture tracks in [`lectures/`](../../lectures/README.md), whose
dependencies are declared in [`learning-graph.yaml`](../../lectures/learning-graph.yaml).

This file is the single historical map. Legacy phase paths remain available
until their content is either migrated or intentionally retired; they should
not be used as the target for new lessons, notebooks, or research artifacts.

| Legacy identifier | Canonical conceptual track | Main learner entry point | Migration status |
|---|---|---|---|
| Phase 1 | Mathematical foundations | [`lectures/01-mathematical-foundations`](../../lectures/01-mathematical-foundations/README.md) | Canonical track available; legacy material retained |
| Phase 2 | Probability, statistics, and stochastic computation | [`lectures/02-probability-statistics`](../../lectures/02-probability-statistics/README.md) and [`lectures/03-stochastic-computation`](../../lectures/03-stochastic-computation/README.md) | Split by conceptual dependency; legacy material retained |
| Phase 3 | Markets and microstructure | [`lectures/04-markets-microstructure`](../../lectures/04-markets-microstructure/README.md) | Canonical track available; legacy material retained |
| Phase 4 | Derivatives and asset pricing | [`lectures/05-derivatives-asset-pricing`](../../lectures/05-derivatives-asset-pricing/README.md) | Canonical track available; legacy material retained |
| Phase 5 | Econometrics and machine learning | [`lectures/06-econometrics-machine-learning`](../../lectures/06-econometrics-machine-learning/README.md) | Canonical track available; legacy material retained |
| Phase 6 | Risk and portfolio construction | [`lectures/07-risk-portfolios-execution-digital-assets`](../../lectures/07-risk-portfolios-execution-digital-assets/README.md) | Combined with execution and digital-asset risk; legacy material retained |
| Phase 7 | Execution, backtesting, and digital assets | [`lectures/07-risk-portfolios-execution-digital-assets`](../../lectures/07-risk-portfolios-execution-digital-assets/README.md) | Combined with risk track; legacy material retained |
| Phase 8 | Research engineering and publication | [`lectures/08-research-engineering-publication`](../../lectures/08-research-engineering-publication/README.md) | Canonical track available; legacy material retained |

## Rules for new work

1. Add theory to the appropriate conceptual track, not to a new `phase-*`
   directory.
2. Add practical notebooks beside the lecture track or link to the canonical
   notebook from [`notebooks/README.md`](../../notebooks/README.md).
3. Use the track name in test, script, and artifact names where a rename is
   appropriate; do not create new `phase01` or `phase-01` identifiers.
4. Keep historical references in this map, release notes, or research records
   when removing them would destroy useful provenance.

The migration is intentionally additive: this document changes the navigation
contract without deleting historical teaching or research artifacts.
