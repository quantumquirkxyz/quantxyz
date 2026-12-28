"""Pure monitoring checks for research and paper-trading simulations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MonitoringSnapshot:
    """Observable state supplied by an external runner."""

    run_id: str
    data_age_seconds: float
    gross_exposure: float
    drawdown: float
    reconciled: bool


def monitoring_alerts(
    snapshot: MonitoringSnapshot,
    *,
    max_data_age_seconds: float,
    max_gross_exposure: float,
    max_drawdown: float,
) -> tuple[str, ...]:
    """Return deterministic alert codes; this function performs no actions."""
    if min(max_data_age_seconds, max_gross_exposure, max_drawdown) < 0:
        raise ValueError("monitoring thresholds must be non-negative")
    alerts: list[str] = []
    if snapshot.data_age_seconds > max_data_age_seconds:
        alerts.append("stale_data")
    if snapshot.gross_exposure > max_gross_exposure:
        alerts.append("gross_exposure_limit")
    if snapshot.drawdown > max_drawdown:
        alerts.append("drawdown_limit")
    if not snapshot.reconciled:
        alerts.append("reconciliation_failure")
    return tuple(alerts)
