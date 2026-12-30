# Quant finance glossary

## Wave 9 frontier terms

- **Conformal prediction** — a calibration method that turns residual scores into
  finite-sample marginal prediction intervals under exchangeability.
- **Fractional Brownian motion** — a Gaussian process with covariance determined
  by a Hurst exponent and generally dependent increments.
- **Rough volatility** — volatility dynamics driven by a low-Hurst, irregular
  Gaussian factor rather than a smooth diffusion.
- **Columnar storage** — typed contiguous data layout used by Arrow and Parquet
  to reduce unnecessary decoding and improve analytical scans.

This glossary is written for a day-one learner. A term is only useful when it
is connected to an observable, an equation, or a software decision.

## Mathematics and probability

1. **Absolute value** — distance from zero; it removes a sign.
2. **Affine map** — a linear map plus a translation.
3. **Algebra** — rules for manipulating quantities and equations.
4. **Basis** — independent vectors that span a space.
5. **Bayes rule** — updates a conditional probability using evidence.
6. **Brownian motion** — continuous random motion with independent Gaussian increments.
7. **CDF** — cumulative distribution function; probability that a variable is below a value.
8. **Central limit theorem** — normalized sums often approach a Gaussian law.
9. **Convergence** — a sequence approaches a limit under a specified notion.
10. **Correlation** — standardized linear co-movement between two variables.
11. **Covariance** — expected product of centered variables.
12. **Derivative** — local rate of change.
13. **Eigenvector** — direction whose orientation is unchanged by a linear map.
14. **Eigenvalue** — scale factor associated with an eigenvector.
15. **Expectation** — probability-weighted average.
16. **Fat tail** — tail probability larger than a thin-tailed reference model.
17. **Gradient** — vector of first partial derivatives.
18. **Hessian** — matrix of second partial derivatives.
19. **Integral** — accumulation or area under a function.
20. **Jacobian** — matrix of first derivatives for a vector-valued map.
21. **Law of large numbers** — sample averages converge under assumptions.
22. **Limit** — value approached near a point or infinity.
23. **Linear algebra** — study of vectors, matrices, and linear maps.
24. **Markov property** — future state depends on the present, not the full past.
25. **Measure** — a consistent way to assign size or probability to sets.
26. **Monte Carlo** — numerical estimation using repeated random samples.
27. **Norm** — a rule measuring vector size.
28. **PDF** — probability density function; integrates to probability.
29. **Quantile** — value below which a chosen probability mass lies.
30. **Random variable** — measurable mapping from outcomes to values.
31. **Radon–Nikodym derivative** — density that changes one measure into another.
32. **Stationarity** — distributional behavior does not change with time.
33. **Stochastic process** — random variables indexed by time or space.
34. **Taylor expansion** — local polynomial approximation.
35. **Variance** — expected squared deviation from the mean.

## Markets and instruments

36. **Ask** — lowest displayed price at which someone offers to sell.
37. **Basis** — difference between related cash and derivative prices.
38. **Bid** — highest displayed price at which someone offers to buy.
39. **Bond** — instrument promising contractual cash flows.
40. **Carry** — expected financing, income, or storage effect from holding an asset.
41. **Convexity** — second-order price sensitivity, especially for bonds.
42. **Credit spread** — yield premium for credit risk over a reference curve.
43. **Derivative** — contract whose value depends on an underlying.
44. **Duration** — first-order sensitivity of a bond price to yield.
45. **Forward** — agreement to transact later at a contracted price.
46. **Futures** — standardized, margined forward contract.
47. **Implied volatility** — volatility that makes a pricing model match a market price.
48. **Liquidity** — ability to trade without large price impact.
49. **Maturity** — contractual time endpoint.
50. **Market maker** — participant quoting both sides and managing inventory risk.
51. **Microstructure** — mechanics of orders, matching, spreads, and price formation.
52. **Option** — right, but not obligation, to transact under specified terms.
53. **Order book** — ranked visible buy and sell orders.
54. **Put-call parity** — no-arbitrage relation linking calls, puts, spot, and bonds.
55. **Repo** — secured borrowing against securities.
56. **Short position** — exposure that benefits from a price decline.
57. **Spot** — current underlying price.
58. **Strike** — contractual exercise price of an option.
59. **Swap** — contract exchanging cash-flow streams.
60. **Yield curve** — rates indexed by maturity.

## Statistics, econometrics, and machine learning

61. **ADF test** — unit-root test with a null of non-stationarity.
62. **ACF** — autocorrelation at different lags.
63. **Alpha** — residual return not explained by the chosen benchmark model.
64. **ARIMA** — autoregressive integrated moving-average time-series model.
65. **Calibration** — estimating model parameters from observations or prices.
66. **Cointegration** — a stable long-run combination of non-stationary series.
67. **Cross-validation** — repeated train/test evaluation for model selection.
68. **Data leakage** — future or test information entering training.
69. **Drift** — change in the data-generating process over time.
70. **Estimator** — rule mapping data to a parameter estimate.
71. **Feature** — input variable supplied to a model.
72. **GARCH** — conditional variance model for volatility clustering.
73. **Heteroskedasticity** — error variance changes with state or time.
74. **Hyperparameter** — setting chosen outside the fitted model parameters.
75. **Inference** — uncertainty statements about parameters or predictions.
76. **Label** — target outcome used for supervised learning.
77. **Ljung–Box test** — checks whether residual autocorrelation remains.
78. **Meta-label** — secondary model deciding whether to act on a primary signal.
79. **Overfitting** — fitting noise that fails out of sample.
80. **PACF** — correlation at a lag after controlling for shorter lags.
81. **Purging** — removing training events overlapping test labels.
82. **Regularization** — penalty or constraint reducing unstable model complexity.
83. **Residual** — observed value minus fitted value.
84. **Robustness** — stability under reasonable perturbations and regimes.
85. **Sharpe ratio** — excess return divided by return volatility under a convention.
86. **Survivorship bias** — excluding failed assets and overstating historical performance.
87. **Triple-barrier label** — outcome determined by profit, stop, or time barrier.
88. **Walk-forward** — sequential training and testing that respects time.

## Risk, portfolio, and execution

89. **Backtest** — historical simulation of a specified strategy and execution model.
90. **Capacity** — capital scale before market impact erodes the strategy.
91. **CVaR** — average loss conditional on exceeding a VaR threshold.
92. **Drawdown** — decline from a previous running wealth peak.
93. **Embargo** — gap after a test period before training observations resume.
94. **Factor exposure** — sensitivity to a systematic risk driver.
95. **HRP** — hierarchical risk parity allocation using a clustering tree.
96. **Kelly fraction** — growth-optimal fraction under a specified probabilistic model.
97. **Kill switch** — control that stops trading when safety conditions fail.
98. **Limit order** — order with a price constraint that may not execute.
99. **Market impact** — price movement caused by one's own trade.
100. **Position sizing** — mapping signal conviction and risk budget to quantity.
101. **Risk budget** — allowed contribution to a risk measure.
102. **Slippage** — difference between expected and realized execution price.
103. **Stress test** — scenario analysis for adverse but plausible conditions.
104. **Turnover** — amount traded relative to portfolio scale.
105. **VaR** — loss quantile at a chosen confidence and horizon.

## Software, data, and production

106. **API** — stable programmatic interface between components.
107. **Assertion** — executable statement of an invariant.
108. **CI** — continuous integration; automated checks on changes.
109. **Data contract** — schema, units, quality rules, and ownership for data.
110. **Dataclass** — Python class whose fields and methods are generated from declarations.
111. **Dependency** — package or module required by another component.
112. **Deterministic seed** — fixed pseudo-random starting state.
113. **ETL** — extract, transform, load data pipeline.
114. **Fixture** — reusable controlled test setup.
115. **Hash** — fixed-length fingerprint of bytes.
116. **Idempotence** — repeating an operation yields the same result.
117. **Manifest** — machine-readable record of inputs, versions, and hashes.
118. **Mypy** — static type checker for Python annotations.
119. **Notebook** — executable document mixing code, narrative, and outputs.
120. **Parquet** — columnar storage format useful for analytical data.
121. **Protocol** — structural interface specifying required behavior.
122. **Property test** — test of a general invariant over many generated cases.
123. **Reproducibility** — another run can obtain the same result from recorded inputs.
124. **Ruff** — fast Python linter and formatter.
125. **Schema** — formal shape, types, and constraints of data.
126. **Unit test** — focused automated test for a small behavior.
127. **Version control** — history of changes to source artifacts.
128. **Workflow** — automated sequence of CI/CD actions.

## Wave 8 advanced terms

129. **COS method** — cosine-series density expansion used for fast option pricing.
130. **CVA** — credit valuation adjustment for expected counterparty loss.
131. **Fourier transform** — representation of a function by complex frequencies.
132. **HJB equation** — dynamic-programming PDE for an optimal-control problem.
133. **Hawkes process** — self-exciting point process whose events raise future intensity.
134. **Kalman gain** — weight that combines a state prediction with a noisy observation.
135. **Likelihood-ratio Greek** — derivative estimator using the score of a path density.
136. **MLMC** — multilevel Monte Carlo estimator using a telescoping sum of corrections.
137. **PFE** — potential future exposure quantile across simulated paths.
138. **Gaussian copula** — dependence construction using correlated latent Gaussian factors.

## Competence check

Explain the difference between a feature, a label, a parameter, and a
hyperparameter using one example from a time-series model. Then define one
assertion that protects against leakage and one that protects against a unit
conversion bug.
