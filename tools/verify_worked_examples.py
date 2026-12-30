"""Check canonical worked examples against the executable quantxyz package."""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from validate_lectures import repository_integrity_errors

from quantxyz.pricing import black_scholes_price

SPOT = 100.0
STRIKE = 100.0
MATURITY = 1.0
RATE = 0.05
VOLATILITY = 0.20
THEORY = (
    ROOT
    / "lectures"
    / "06-derivatives-and-volatility"
    / "notes"
    / "01-derivatives-volatility-overview.md"
)
EXPECTED_CALL = 10.450583572185565
EXPECTED_PUT = 5.573526022256971
TOLERANCE = 1e-10


def verify_black_scholes_example() -> list[str]:
    """Return discrepancies for the canonical call/put and parity example."""
    call = float(black_scholes_price(SPOT, STRIKE, MATURITY, RATE, VOLATILITY, "call"))
    put = float(black_scholes_price(SPOT, STRIKE, MATURITY, RATE, VOLATILITY, "put"))
    parity_rhs = SPOT - STRIKE * math.exp(-RATE * MATURITY)
    discrepancies: list[str] = []
    for label, actual, expected in (
        ("call", call, EXPECTED_CALL),
        ("put", put, EXPECTED_PUT),
        ("call-put parity", call - put, parity_rhs),
    ):
        if not math.isclose(actual, expected, rel_tol=TOLERANCE, abs_tol=TOLERANCE):
            discrepancies.append(f"{label}: expected {expected:.12f}, got {actual:.12f}")
    if not THEORY.is_file():
        discrepancies.append(f"canonical theory note is missing: {THEORY.relative_to(ROOT)}")
    else:
        theory = THEORY.read_text(encoding="utf-8")
        for value in ("10.450584", "5.573526", "4.87705755"):
            if value not in theory:
                discrepancies.append(f"theory note is missing canonical value {value}")
    return discrepancies


def main() -> int:
    discrepancies = verify_black_scholes_example()
    discrepancies.extend(repository_integrity_errors())
    if discrepancies:
        for discrepancy in discrepancies:
            print(f"- {discrepancy}")
        return 1
    print("verified canonical Black–Scholes worked example against quantxyz")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
