# Worked problem: annualized basis

With spot $200$, future $202$, and $d=10$, basis is
$(202/200-1)(365/10)=.365$, or $36.5\%$ annualized. The high annualization is
mechanical and becomes unstable for very short horizons.

## Applied derivation for basis and liquidation

The governing quantity is (F/S-1)365/d; the scope is carry, margin, and liquidation. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge.

The audit below records the model boundary before arithmetic. A reviewer can therefore distinguish an algebraic identity from an empirical assumption.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice.
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary.
A perturbation check changes one input and records the direction and magnitude of the response.
A data check records source, block or bar timestamp, units, and missing-value policy before estimation.
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration.
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand.
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF.
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability.
