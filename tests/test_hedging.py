import math

import pytest

from quantxyz.pricing import one_step_delta_hedge_pnl


def test_delta_hedge_pnl_is_finite() -> None:
    pnl = one_step_delta_hedge_pnl(100, 102, 100, 1, 1 / 252, 0.03, 0.2)
    assert math.isfinite(pnl)


def test_delta_hedge_rejects_invalid_step() -> None:
    with pytest.raises(ValueError, match="dt"):
        one_step_delta_hedge_pnl(100, 102, 100, 1, 1, 0.03, 0.2)
