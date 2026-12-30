# References — Track 06

## Primary texts and papers

- Campbell, J. Y., Lo, A. W., & MacKinlay, A. C. *The Econometrics of Financial Markets*. Princeton University Press. Core reference for return predictability and financial econometrics.
- Hastie, T., Tibshirani, R., & Wainwright, M. *Statistical Learning with Sparsity*. CRC Press. Regularization and high-dimensional inference.
- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press. Probabilistic modelling and predictive uncertainty.
- White, H. (2000). “A Reality Check for Data Snooping.” *Econometrica*, 68(5), 1097–1126. Multiple-testing control for data-snooping concerns.

## Official digital resources

- scikit-learn, [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit): chronological cross-validation with optional gaps.
- scikit-learn, [cross-validation guide](https://scikit-learn.org/stable/modules/cross_validation): why ordinary shuffled validation is inappropriate for dependent time series.
- statsmodels, [time-series analysis](https://www.statsmodels.org/stable/tsa.html): AR, ARIMA, VAR, state-space models, diagnostics, and prediction intervals.
- statsmodels, [forecasting example](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html): worked state-space forecasting workflow.

## Repository linkage

- Source APIs: `src/quantxyz/features` and `src/quantxyz/forecasting`.
- Research protocol: `research/forecasting/synthetic-baseline-protocol.md`.
- Notebook: `notebooks/forecasting-leakage-and-baselines.ipynb`.

## Limitations

These references and synthetic examples do not establish predictability in a selected market. Any empirical result requires a point-in-time dataset, preregistered protocol, cost model, and independent reproduction.
