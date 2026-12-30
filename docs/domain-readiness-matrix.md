# Domain readiness matrix

This matrix reports the evidence currently present in the repository. A domain
is not complete merely because code or a lesson exists: promotion also requires
tests, reproducibility evidence, limitations, and independent review where the
research protocol calls for it.

| Conceptual track | Current evidence | Remaining high-value evidence | Status |
|---|---|---|---|
| Mathematical foundations | Linear algebra, estimators, bootstrap, Monte Carlo, optimization, tests, lecture notes | Numerical-error study, coverage/convergence report, independent replay | Foundation implemented |
| Probability and statistics | Expectation, covariance, bootstrap notebook and theory | Broader measure-theoretic probability and inference studies | Foundation implemented |
| Stochastic computation | Brownian/GBM simulation, Euler/Milstein, tests, lecture notes | PDE methods, variance reduction, calibration diagnostics | Vertical slice |
| Markets and microstructure | Typed records, ordering checks, spread, imbalance, microprice, replay material | Licensed venue manifest, snapshot/delta reconstruction, cost report | Vertical slice |
| Derivatives and asset pricing | Black–Scholes pricing, Greeks, implied volatility, hedging material | Curves, surfaces, arbitrage diagnostics, calibration and hedging report | Vertical slice |
| Econometrics and machine learning | Chronological/purged splits, leakage checks, forecasting material | Baselines, preregistered untouched-test study, uncertainty and cost analysis | Vertical slice |
| Risk, portfolios, execution, and digital assets | Portfolio constraints, tail metrics, cost accounting, protocol-risk metadata | Covariance comparison, attribution, event-driven study, on-chain provenance | Vertical slice |
| Research engineering and publication | Run IDs, hashes, model cards, monitoring, publication material | End-to-end independent reproduction and archival release | Architecture implemented |

## Verification commands

```bash
python tools/validate_lectures.py
python tools/validate_notebooks.py --allow-unexecuted
python tools/validate_latex.py
make quality
```

The reproducibility workflow builds a source manifest and runs the test suite
inside a fresh virtual environment with the `dev` and `notebooks` extras
installed. Synthetic notebook outputs are educational diagnostics; they are
not market evidence or proof of a live trading edge.
