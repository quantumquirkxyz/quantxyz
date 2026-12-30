"""Leakage-aware feature builders for ordered synthetic studies."""

from __future__ import annotations

from collections.abc import Sequence

import pandas as pd


def validate_timestamped_frame(frame: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
    """Return a sorted copy after validating a non-null, monotone timestamp column."""
    if timestamp_col not in frame.columns:
        raise KeyError(f"missing timestamp column: {timestamp_col}")
    if frame.empty:
        raise ValueError("frame must contain at least one row")
    if frame[timestamp_col].isna().any():
        raise ValueError("timestamps must not be null")
    result = frame.copy()
    result[timestamp_col] = pd.to_datetime(result[timestamp_col], utc=True)
    result = result.sort_values(timestamp_col, kind="mergesort").reset_index(drop=True)
    if result[timestamp_col].duplicated().any():
        raise ValueError("timestamps must be unique for deterministic feature construction")
    return result


def _validate_columns(frame: pd.DataFrame, columns: Sequence[str]) -> tuple[str, ...]:
    selected = tuple(columns)
    if not selected:
        raise ValueError("columns must not be empty")
    missing = [column for column in selected if column not in frame.columns]
    if missing:
        raise KeyError(f"missing feature columns: {missing}")
    return selected


def _validate_lags(lags: Sequence[int]) -> tuple[int, ...]:
    values = tuple(lags)
    if not values or any(lag <= 0 for lag in values):
        raise ValueError("lags must contain positive integers")
    if len(set(values)) != len(values):
        raise ValueError("lags must be unique")
    return values


def lag_features(
    frame: pd.DataFrame,
    columns: Sequence[str],
    *,
    timestamp_col: str = "timestamp",
    lags: Sequence[int] = (1,),
) -> pd.DataFrame:
    """Build strictly historical lag features from a timestamp-indexed frame.

    The row at time t receives values observed at earlier rows only. No forward
    fill or interpolation is applied because either can leak information.
    """
    ordered = validate_timestamped_frame(frame, timestamp_col)
    selected = _validate_columns(ordered, columns)
    lag_values = _validate_lags(lags)
    result = ordered[[timestamp_col]].copy()
    for column in selected:
        for lag in lag_values:
            result[f"{column}_lag_{lag}"] = ordered[column].shift(lag)
    return result


def rolling_features(
    frame: pd.DataFrame,
    columns: Sequence[str],
    *,
    timestamp_col: str = "timestamp",
    windows: Sequence[int] = (5,),
    min_periods: int | None = None,
) -> pd.DataFrame:
    """Build historical rolling mean and standard deviation features.

    The current row is excluded with shift(1). Therefore a feature timestamp
    never uses the observation whose target may be defined from that same row.
    """
    ordered = validate_timestamped_frame(frame, timestamp_col)
    selected = _validate_columns(ordered, columns)
    window_values = tuple(windows)
    if not window_values or any(window <= 0 for window in window_values):
        raise ValueError("windows must contain positive integers")
    if len(set(window_values)) != len(window_values):
        raise ValueError("windows must be unique")
    if min_periods is not None and min_periods <= 0:
        raise ValueError("min_periods must be positive when provided")
    result = ordered[[timestamp_col]].copy()
    for column in selected:
        historical = ordered[column].shift(1)
        for window in window_values:
            periods = min_periods if min_periods is not None else window
            rolling = historical.rolling(window=window, min_periods=periods)
            result[f"{column}_rolling_mean_{window}"] = rolling.mean()
            result[f"{column}_rolling_std_{window}"] = rolling.std(ddof=1)
    return result
