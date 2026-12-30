# Phase 5 — Econometrics, Time Series and ML

## Forecasting target and information set

Let (y_{t+h}) be the target and (mathcal F_t) the information available at decision time (t). A feature (x_t) is admissible only if it is measurable with respect to (mathcal F_t). Using a feature computed with a close, revision or label that occurs after (t) is look-ahead leakage even when the column name appears harmless.

## Chronological validation

Randomly shuffling dependent observations can put future regimes in the training set. Use chronological splits, and use purging/embargo when labels overlap. The test set must remain untouched until the primary analysis is frozen. Hyperparameter selection belongs inside the training/validation portion.

## Baselines and uncertainty

A predictive study must compare against a simple benchmark, such as a constant mean, historical volatility or random-walk forecast as appropriate. Report the target definition, horizon, units, missing-value rules, number of candidate models, selection procedure, confidence intervals or resampling method, and transaction-cost sensitivity where decisions are traded.

A positive out-of-sample score is not automatically an economic edge. It can disappear after costs, capacity limits, turnover, regime changes or multiple-testing correction.

## Competence check

Give one example of leakage caused by a timestamp mismatch and one example caused by a revised data field.
