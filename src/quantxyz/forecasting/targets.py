"""Timestamp-aware target construction for ordered financial observations."""

from __future__ import annotations

import numpy as np
import pandas as pd

from quantxyz.features.builders import validate_timestamped_frame


def forward_return_target(
    frame: pd.DataFrame,
    *,
    price_col: str = "price",
    timestamp_col: str = "timestamp",
    horizon: int = 1,
    log_return: bool = False,
) -> pd.DataFrame:
    """Construct a forward return and its realization timestamp.

    For row i, the target is computed from price[i] to price[i + horizon].
    The returned target_time makes the information boundary explicit:
    features timestamped at timestamp must not be later than this boundary,
    and training/test splits must be based on the feature timestamp.
    """
    if horizon <= 0:
        raise ValueError("horizon must be positive")
    ordered = validate_timestamped_frame(frame, timestamp_col)
    if price_col not in ordered.columns:
        raise KeyError(f"missing price column: {price_col}")
    prices = pd.to_numeric(ordered[price_col], errors="coerce")
    if prices.isna().any() or (prices <= 0).any():
        raise ValueError("prices must be finite and strictly positive")
    future_prices = prices.shift(-horizon)
    ratio = future_prices / prices
    values = np.log(ratio) if log_return else ratio - 1.0
    result = ordered[[timestamp_col]].rename(columns={timestamp_col: "feature_time"})
    result["target_time"] = ordered[timestamp_col].shift(-horizon)
    result["target"] = values
    result["horizon"] = horizon
    return result.dropna(subset=["target_time", "target"]).reset_index(drop=True)
