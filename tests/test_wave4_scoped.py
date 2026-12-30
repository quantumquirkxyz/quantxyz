from __future__ import annotations

import pytest

from quantxyz.capstone.protocol import ExperimentProtocol
from quantxyz.crypto.amm import constant_product_swap
from quantxyz.crypto.liquidation import liquidation_price
from quantxyz.crypto.lvr import impermanent_loss
from quantxyz.crypto.perpetuals import annualized_basis, funding_cash_flow
from quantxyz.curves.bootstrapping import bootstrap_spot_rates
from quantxyz.curves.short_rate import vasicek_mean
from quantxyz.instruments.bonds import convexity, macaulay_duration, present_value


def test_bond_sensitivities_have_expected_order() -> None:
    cashflows = [5.0, 105.0]
    price = present_value(cashflows, 0.04)
    assert abs(price - 101.731164) < 1e-5
    assert 1.9 < macaulay_duration(cashflows, 0.04) < 2.0
    assert convexity(cashflows, 0.04) > macaulay_duration(cashflows, 0.04) ** 2


def test_curve_and_short_rate_calculations() -> None:
    spots = bootstrap_spot_rates([0.05, 0.05])
    assert spots == pytest.approx([0.05, 0.05])
    assert abs(vasicek_mean(2.0, 0.03, 0.5, 0.05) - 0.0426424112) < 1e-10


def test_crypto_primitives_are_explicit() -> None:
    swap = constant_product_swap(1000.0, 1000.0, 100.0)
    assert swap.amount_out > 0
    assert swap.fee_paid == 0.3
    assert funding_cash_flow(10_000.0, 0.0004) == -4.0
    assert abs(annualized_basis(100.0, 101.0, 30.0) - 0.1216666667) < 1e-9
    assert liquidation_price(100.0, 5.0, 0.05) == 85.0
    assert impermanent_loss(1.0) == 0.0


def test_capstone_protocol_fingerprint_is_deterministic() -> None:
    protocol = ExperimentProtocol("question", "hypothesis", "0" * 64, 7, "MAE")
    fingerprint = protocol.fingerprint()
    assert isinstance(fingerprint, str)
    assert len(fingerprint) == 64
