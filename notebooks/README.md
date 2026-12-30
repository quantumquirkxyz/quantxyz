# Notebooks

Notebooks are used for teaching, exploration, visualization, and experiment reports. They are not the canonical location for reusable logic. The learner-facing notebooks now live beside their conceptual lecture tracks under [`lectures/`](../lectures/README.md).

Rules:

1. Start each notebook with a research or learning objective.
2. Record data provenance and environment assumptions.
3. Keep deterministic setup and random seeds explicit.
4. Move reusable functions into src/quantxyz/ and test them.
5. End with limitations and a falsification or next-validation section.

Suggested naming: `<topic>-<sequence>-<short-name>.ipynb`. Avoid phase numbers in new paths; use the domain track and concept instead.

## Canonical lecture notebooks

These are the primary practical materials. Each track pairs Markdown theory with a notebook containing calculations, assertions, visualizations, deterministic inputs, and limitations.

- [Mathematical foundations](../lectures/01-mathematical-foundations/README.md)
- [Probability and statistics](../lectures/02-probability-statistics/README.md)
- [Stochastic computation](../lectures/03-stochastic-computation/README.md)
- [Markets and microstructure](../lectures/04-markets-microstructure/README.md)
- [Derivatives and asset pricing](../lectures/05-derivatives-asset-pricing/README.md)
- [Econometrics and machine learning](../lectures/06-econometrics-machine-learning/README.md)
- [Risk, portfolios, execution, and digital assets](../lectures/07-risk-portfolios-execution-digital-assets/README.md)
- [Research engineering and publication](../lectures/08-research-engineering-publication/README.md)

## Historical phase references

Former phase notebook paths are not learner-facing paths and are not recreated
as broken links here. Their migration status is documented in the
[phase debris inventory](../docs/migration/phase-debris-inventory.md) and the
[legacy phase map](../docs/migration/legacy-phase-map.md). Use the canonical
track links above for all active notebooks.

Validate the canonical and legacy notebook contracts with:

```bash
python tools/validate_notebooks.py
```

Notebook outputs are educational diagnostics. They are not evidence of a live trading edge.
