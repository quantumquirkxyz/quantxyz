import pytest

from quantxyz.financial_engineering.contract import CHAINS, ValuationChain


@pytest.mark.parametrize("domain", tuple(CHAINS))
def test_complete_financial_chain_requires_all_valuation_steps(domain: str) -> None:
    chain = ValuationChain.complete(domain, {"boundary_case"})
    assert chain.completed_steps == frozenset(CHAINS[domain])


def test_financial_chain_rejects_missing_step() -> None:
    with pytest.raises(ValueError, match="incomplete derivatives"):
        ValuationChain("derivatives", frozenset({"payoff"}), frozenset({"parity"}))


def test_financial_chain_rejects_unknown_domain() -> None:
    with pytest.raises(ValueError, match="unknown"):
        ValuationChain("unknown", frozenset(), frozenset({"check"}))
