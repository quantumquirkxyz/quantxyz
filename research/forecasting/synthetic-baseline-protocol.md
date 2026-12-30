# Synthetic Baseline Protocol

## Question

Can the repository construct timestamp-safe features and evaluate deterministic
forecasting baselines without using future observations?

## Synthetic data-generating process

Use an explicitly seeded process:

x_t = 0.8 x_(t-1) + epsilon_t
y_(t+1) = 0.25 x_t + eta_(t+1)

where epsilon_t and eta_t are independent zero-mean normal draws with
pre-declared standard deviations. The process is a software test fixture, not a
claim about financial returns.

## Procedure

1. Generate an ordered UTC timestamp index and the synthetic series.
2. Construct lagged and rolling features from observations strictly before the
   current timestamp.
3. Construct the one-step target with forward_return_target or an equivalent
   explicitly specified target.
4. Remove rows with unavailable historical features before fitting.
5. Use the first 70% of the remaining observations for training and the final
   30% for evaluation.
6. Fit LastValueBaseline and LinearRegressionBaseline once per split.
7. Report MSE, MAE, and directional accuracy together with train/test sizes.
8. Repeat only when the protocol explicitly declares a seed set; do not select a
   favorable seed after observing results.

## Falsification and limitations

The implementation fails this protocol if a feature timestamp is later than its
corresponding information boundary, if timestamps are shuffled, or if test rows
are used during fitting. A passing synthetic test demonstrates only that the
specified software path obeys the declared contract. It does not validate a
market hypothesis or imply economic value.
