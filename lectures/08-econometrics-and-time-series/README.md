# Domain 08 — Econometrics and Time Series

This track develops statistically defensible forecasting research. It is organized by concepts and research decisions rather than by repository phase numbers.

## Learning sequence

1. **Data-generating process and targets** — define the observable, horizon, units, timestamp semantics, and estimand.
2. **Dependence and stationarity** — understand why financial observations are not independent and why shuffled validation is invalid.
3. **Features and leakage** — construct features using only information available at decision time.
4. **Forecasting baselines** — compare naive, linear, and regularized models before nonlinear models.
5. **Inference and evaluation** — use chronological splits, uncertainty intervals, calibration, and cost-aware metrics.
6. **Research discipline** — preregister hypotheses, control multiple testing, and report negative results.

## Artifacts

- [Data-generating processes](notes/01-data-generating-processes.md)
- [Leakage-safe forecasting](notes/02-leakage-safe-forecasting.md)
- [Inference and model evaluation](notes/03-inference-and-evaluation.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-leakage-safe-forecasting.md)
- [References](references.md)
- [Practical notebook](notebooks/forecasting-leakage-and-baselines.ipynb)
- [Assets policy](assets/README.md)

## Competence check

Given a price series (P_t), define a one-period log-return target, construct a lagged feature, prove that the feature is measurable with respect to (mathcal{F}_t), and explain why a random shuffle can create an optimistic estimate of generalization error.

All examples in this track are synthetic and educational. They do not establish a trading edge.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [8.1 — returns and stylized facts](8.1-returns-and-stylized-facts/)
- [8.2 — stationarity acf and ljung box](8.2-stationarity-acf-and-ljung-box/)
- [8.3 — arma and arima](8.3-arma-and-arima/)
- [8.4 — unit roots adf kpss](8.4-unit-roots-adf-kpss/)
- [8.5 — arch garch and realized volatility](8.5-arch-garch-and-realized-volatility/)
- [8.6 — var granger and cointegration](8.6-var-granger-and-cointegration/)
- [8.7 — pairs trading and ornstein uhlenbeck](8.7-pairs-trading-and-ornstein-uhlenbeck/)
