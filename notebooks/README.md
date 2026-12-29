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

## Legacy notebook index

The following paths are retained for historical compatibility while the migration is completed. They are deterministic and offline by default:

- [Phase 1 — Numerical foundations](phase-01/01-numerical-foundations.ipynb)
- [Phase 2 — Stochastic computation](phase-02/01-stochastic-computation.ipynb)
- [Phase 3 — Synthetic order-book replay](phase-03/synthetic_order_book_replay.ipynb)
- [Phase 4 — Derivatives pricing and Greeks](phase-04/derivatives_pricing_and_greeks.ipynb)
- [Phase 5 — Leakage-safe forecasting](phase-05/leakage_safe_forecasting.ipynb)
- [Phase 6 — Portfolio risk engineering](phase-06/portfolio_risk_engineering.ipynb)
- [Phase 7 — Event backtesting and walk-forward analysis](phase-07/event_backtesting_and_walk_forward.ipynb)
- [Phase 8 — Reproducibility, monitoring and model cards](phase-08/reproducibility_monitoring_and_model_cards.ipynb)

Validate the canonical and legacy notebook contracts with:

```bash
python tools/validate_notebooks.py
```

Notebook outputs are educational diagnostics. They are not evidence of a live trading edge.
