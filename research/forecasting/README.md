# Phase 5 Forecasting Research

This directory contains synthetic-only forecasting protocols and result contracts.
It does not contain market data, investment advice, or evidence of a live trading
edge.

## Current implementation

- quantxyz.features.lag_features creates strictly historical lag features.
- quantxyz.features.rolling_features excludes the current observation.
- quantxyz.forecasting.forward_return_target records both feature and target
  timestamps.
- LastValueBaseline is a persistence baseline.
- LinearRegressionBaseline is a deterministic ordinary-least-squares baseline.
- chronological_evaluate fits only on the chronological training prefix.

## Required study sequence

1. Define the target, horizon, timestamp semantics, and synthetic data-generating
   process before inspecting results.
2. Build features using only observations available at the feature timestamp.
3. Split by time; never shuffle or select hyperparameters using the final test set.
4. Compare the baselines against a pre-declared naive reference.
5. Report errors, uncertainty, turnover proxies, and limitations.
6. Reproduce from a clean checkout and record the configuration hash.

Synthetic results can validate software contracts and expose leakage. They cannot
establish profitability, capacity, or generalization to any live market.
