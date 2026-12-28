"""Metadata-only controls for crypto and DeFi research."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProtocolRisk:
    """Declare protocol risks before using on-chain or venue data."""

    custody: str
    oracle: str
    smart_contract: str
    bridge: str
    finality: str

    def unresolved(self) -> tuple[str, ...]:
        fields = {
            "custody": self.custody,
            "oracle": self.oracle,
            "smart_contract": self.smart_contract,
            "bridge": self.bridge,
            "finality": self.finality,
        }
        return tuple(name for name, value in fields.items() if not value.strip())


def validate_protocol_risk(risk: ProtocolRisk) -> None:
    """Require every protocol-risk field to be explicitly documented."""
    unresolved = risk.unresolved()
    if unresolved:
        raise ValueError("unresolved protocol risks: " + ", ".join(unresolved))
