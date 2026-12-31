import pytest

from quantxyz.fixed_income.cds import cds_legs, cds_par_spread, cds_recovery_sensitivity


def test_cds_legs_and_par_spread_are_positive() -> None:
    protection, annuity = cds_legs(0.03, 0.4, 0.02, 5.0)
    assert protection > 0 and annuity > 0
    assert cds_par_spread(0.03, 0.4, 0.02, 5.0) == pytest.approx(protection / annuity)


def test_cds_recovery_sensitivity_is_negative() -> None:
    assert cds_recovery_sensitivity(0.03, 0.4, 0.02, 5.0) < 0
