# Worked problem: a leakage-safe lag feature

## Assumptions

Prices are observed in chronological order, the decision is made after
observing $P_t$ and before observing $P_{t+1}$, and timestamps are aligned
without look-ahead.

Let (P_t) be an observed price and define the one-period log return

$$
r_{t+1}=\log(P_{t+1})-\log(P_t).
$$

The feature (x_t=\log(P_t)-\log(P_{t-1})) is available at decision time (t), whereas (r_{t+1}) uses (P_{t+1}) and is the target. Split observations chronologically, fit the baseline only on the training interval, and evaluate on the later interval. Shuffling the rows can mix future regimes into training and produce an invalid estimate of generalization.
