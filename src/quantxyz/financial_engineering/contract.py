"""Completeness contracts for financial-engineering valuation chains."""

from __future__ import annotations

from dataclasses import dataclass

CHAINS = {
    "derivatives": ("payoff", "pricing", "greeks", "hedging", "pnl_attribution", "model_risk"),
    "fixed_income": (
        "cash_flows",
        "discount_factors",
        "zero_curve",
        "forward_curve",
        "calibration",
        "duration_convexity",
        "scenario_risk",
    ),
    "credit": (
        "hazard_rate",
        "survival_probability",
        "default_leg",
        "premium_leg",
        "cds_spread",
        "recovery_sensitivity",
        "xva",
    ),
    "defi": (
        "invariant",
        "lp_pnl",
        "impermanent_loss",
        "fee_income",
        "adverse_selection",
        "oracle_risk",
        "contract_risk",
        "mev",
        "gas",
        "reorg",
        "bridge_risk",
    ),
}


@dataclass(frozen=True)
class ValuationChain:
    domain: str
    completed_steps: frozenset[str]
    numerical_checks: frozenset[str]

    def __post_init__(self) -> None:
        if self.domain not in CHAINS:
            raise ValueError(f"unknown financial-engineering domain: {self.domain}")
        missing = set(CHAINS[self.domain]) - self.completed_steps
        if missing:
            raise ValueError(f"incomplete {self.domain} chain: {sorted(missing)}")
        if not self.numerical_checks:
            raise ValueError("at least one numerical invariant check is required")

    @classmethod
    def complete(cls, domain: str, numerical_checks: set[str]) -> ValuationChain:
        return cls(domain, frozenset(CHAINS[domain]), frozenset(numerical_checks))
