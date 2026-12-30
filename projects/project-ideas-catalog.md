# Project ideas catalog

Each idea is intentionally concrete. Use deterministic synthetic data when a
free point-in-time source is unavailable. Every project should publish code,
tests, a manifest, a plot with interpretation, and a failure analysis.

## Beginner

| # | Role | Problem and prerequisites | Data / deliverables / metric | Pitfall |
|---|---|---|---|---|
| 1 | Pricing Quant | Compound a deposit; algebra and logs | synthetic rates; curve plot; discount error | mix simple and continuous rates |
| 2 | Pricing Quant | Price a coupon bond; sums and exponentials | synthetic cash flows; price sensitivity; absolute error | wrong maturity units |
| 3 | Quant Researcher | Estimate a Gaussian tail; probability | seeded draws; confidence interval; coverage | confuse density and probability |
| 4 | Quant Researcher | Compare sample mean and median; statistics | seeded heavy tails; bias and RMSE | use one random seed only |
| 5 | Risk Quant | Build a return histogram; variance | synthetic returns; quantile table; calibration plot | omit units and sample size |
| 6 | Quant Dev | Implement stable log-sum-exp; NumPy | deterministic arrays; overflow regression test | direct exponentiation overflow |
| 7 | Data Engineer | Validate a CSV schema; Python typing | synthetic rows; reject bad types; pass rate | coerce invalid values silently |
| 8 | Quant Dev | Build a reproducible CLI; packaging | local package; hash manifest; exit code | hidden working-directory state |

## Intermediate

| # | Role | Problem and prerequisites | Data / deliverables / metric | Pitfall |
|---|---|---|---|---|
| 9 | Pricing Quant | Binomial versus BSM; no-arbitrage | synthetic tree; convergence table; price error | compare different conventions |
| 10 | Pricing Quant | Infer implied volatility; root finding | option grid; solver residual; iteration plot | accept a non-root |
| 11 | Pricing Quant | Plot a volatility smile; interpolation | synthetic smile; monotonicity tests; RMSE | extrapolate beyond data |
| 12 | Risk Quant | Duration and convexity; calculus | bond curve shocks; DV01; approximation error | shock rates as prices |
| 13 | Quant Researcher | Fit GARCH(1,1); time series | seeded returns; residual tests; QLIKE | fit and evaluate on same period |
| 14 | Quant Researcher | Cointegration pairs; regression | synthetic integrated series; spread z-score; hit rate | test many pairs without correction |
| 15 | Quant Researcher | ADF/KPSS diagnostic dashboard | controlled stationary/nonstationary data; decision table | treat a test as a proof |
| 16 | Quant Dev | Replay a small order book; heaps | synthetic events; fill ledger; replay equivalence | reorder events by arrival time |
| 17 | Risk Quant | Compare VaR and CVaR; quantiles | seeded fat tails; exceedance chart; coverage | ignore tail sample size |
| 18 | DeFi Quant | Constant-product AMM; calculus | synthetic reserves; impact curve; invariant | forget fees remain in pool |
| 19 | Data Engineer | Point-in-time feature join; timestamps | bitemporal tables; leakage test; zero future rows | use latest revised data |
| 20 | Quant Dev | Add transaction costs to a backtest | synthetic orders; gross/net chart; cost attribution | assume fills at mid |

## Advanced

| # | Role | Problem and prerequisites | Data / deliverables / metric | Pitfall |
|---|---|---|---|---|
| 21 | Quant Researcher | Purged K-fold validation; event intervals | seeded labels; fold timeline; leakage count | purge only adjacent rows |
| 22 | Quant Researcher | Triple-barrier labeling; path dependence | synthetic bars; labels; class balance | tune barriers on test data |
| 23 | Quant Researcher | Meta-label a primary signal; calibration | deterministic scores; reliability curve; Brier score | report accuracy without costs |
| 24 | Quant Dev | LOB event replay; complexity | synthetic event stream; O(log n) queue; replay hash | use an unsorted list at scale |
| 25 | Quant Dev | Almgren–Chriss schedule; optimization | impact parameters; cost frontier; sensitivity | optimize with unrealistic liquidity |
| 26 | Risk Quant | HRP allocation; covariance estimation | seeded returns; clusters; turnover; drawdown | use unstable sample covariance |
| 27 | Risk Quant | Stress portfolio factors; linear algebra | factor shocks; loss decomposition; tail table | call historical scenario universal |
| 28 | Pricing Quant | Local-vol surface diagnostics; PDE intuition | synthetic surface; arbitrage flags; heatmap | interpolate negative variance |
| 29 | DeFi Quant | Impermanent loss and LVR; AMM math | price-ratio grid; IL curve; fee break-even | ignore rebalancing path |
| 30 | Data Engineer | Parquet partitions and manifests; filesystems | synthetic partitions; SHA-256 lineage; replay | partition by future information |
| 31 | Quant Dev | Deterministic experiment runner; protocols | config files; run hash; rerun equality | seed only NumPy but not all RNGs |
| 32 | Quant Researcher | Drift monitoring; distribution metrics | train/live synthetic windows; PSI/KS; alert rule | alert on harmless seasonality |

## Research and portfolio

| # | Role | Problem and prerequisites | Data / deliverables / metric | Pitfall |
|---|---|---|---|---|
| 33 | Pricing Quant | American option tree and early exercise | synthetic rates; exercise map; convergence | compare to European payoff |
| 34 | Quant Researcher | Cross-asset factor model | public daily data or synthetic factors; exposures; out-of-sample R2 | survivorship and look-ahead |
| 35 | Risk Quant | Scenario engine for a multi-asset book | deterministic shocks; PnL attribution; max loss | double-count correlated shocks |
| 36 | Quant Dev | Event-driven execution simulator | order events; latency model; fill ratio; net PnL | skip partial fills |
| 37 | DeFi Quant | Perpetual funding and liquidation monitor | synthetic marks; liquidation bands; false-alert rate | confuse index and mark price |
| 38 | Data Engineer | Research lake with PIT contracts | partitioned files; manifest; schema evolution test | mutate historical partitions |
| 39 | Quant Researcher | Regime-aware volatility model | seeded regimes; forecast loss; regime confusion | select regime count in-sample |
| 40 | Quant Dev | Production model card and release gate | package artifact; tests; reproducibility report | omit known limitations |
| 41 | Pricing Quant | Calibrate a stochastic-volatility toy model | synthetic option surface; parameter residuals; stability | claim identifiability without checks |
| 42 | Quant Researcher | Multiple-testing audit for signals | catalog of hypotheses; DSR/PBO report; holdout result | keep only the best backtest |
| 43 | Risk Quant | Liquidity-adjusted risk budget | synthetic spreads and depth; liquidation stress; capacity curve | treat volume as executable capacity |
| 44 | DeFi Quant | Oracle manipulation stress test | simulated oracle updates; loss surface; kill switch | assume oracle latency is zero |

## Evaluation rubric

Grade each project on: mathematical derivation (25%), code/API quality (20%),
data and information-boundary integrity (20%), tests and reproducibility (20%),
and interpretation of limitations (15%). A high score requires an honest
negative result when the predeclared criterion fails.
