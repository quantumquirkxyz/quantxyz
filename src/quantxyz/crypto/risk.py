"""Structured metadata for crypto and DeFi research risk review."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CryptoRiskMetadata:
    """Document protocol and custody dependencies without assessing them."""

    protocol: str
    chain: str
    oracle_dependency: bool = False
    smart_contract_audit: bool = False
    bridge_dependency: bool = False
    custody_model: str = "unspecified"
    finality_seconds: float | None = None
    stablecoin_exposure: float = 0.0
    liquidation_risk: str = "unspecified"
    notes: str = ""

    def validate(self) -> None:
        """Validate metadata completeness and bounded exposure values."""
        if not self.protocol.strip() or not self.chain.strip():
            raise ValueError("protocol and chain are required")
        if self.finality_seconds is not None and self.finality_seconds < 0:
            raise ValueError("finality_seconds must be non-negative")
        if not 0.0 <= self.stablecoin_exposure <= 1.0:
            raise ValueError("stablecoin_exposure must lie in [0, 1]")
        if not self.custody_model.strip() or not self.liquidation_risk.strip():
            raise ValueError("custody_model and liquidation_risk are required")


@dataclass(frozen=True)
class ProtocolRisk:
    """Compatibility metadata for explicit protocol-risk fields."""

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
    """Reject protocol metadata with undocumented risk dimensions."""
    unresolved = risk.unresolved()
    if unresolved:
        raise ValueError("unresolved protocol risks: " + ", ".join(unresolved))
