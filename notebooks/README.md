# Notebooks

Notebooks are used for teaching, exploration, visualization, and experiment reports. They are not the canonical location for reusable logic.

Rules:

1. Start each notebook with a research or learning objective.
2. Record data provenance and environment assumptions.
3. Keep deterministic setup and random seeds explicit.
4. Move reusable functions into src/quantxyz/ and test them.
5. End with limitations and a falsification or next-validation section.

Suggested naming: <phase>-<topic>-<sequence>-<short-name>.ipynb.


## Phase notebooks

All phase notebooks are deterministic and offline by default:

- [Phase 1 — Numerical foundations](phase-01/01-numerical-foundations.ipynb)
- [Phase 2 — Stochastic computation](phase-02/01-stochastic-computation.ipynb)
- [Phase 3 — Synthetic order-book replay](phase-03/synthetic_order_book_replay.ipynb)
- [Phase 4 — Derivatives pricing and Greeks](phase-04/derivatives_pricing_and_greeks.ipynb)
- [Phase 5 — Leakage-safe forecasting](phase-05/leakage_safe_forecasting.ipynb)
- [Phase 6 — Portfolio risk engineering](phase-06/portfolio_risk_engineering.ipynb)
- [Phase 7 — Event backtesting and walk-forward analysis](phase-07/event_backtesting_and_walk_forward.ipynb)
- [Phase 8 — Reproducibility, monitoring and model cards](phase-08/reproducibility_monitoring_and_model_cards.ipynb)

Validate notebook structure and offline-import rules with:

```bash
python tools/validate_notebooks.py
```

Notebook outputs are educational diagnostics. They are not evidence of a live trading edge.
