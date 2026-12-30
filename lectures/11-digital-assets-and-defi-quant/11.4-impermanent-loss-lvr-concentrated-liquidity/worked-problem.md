# Worked problem: price halves

For $p=.5$, $\sqrt p=.7071067812$. Pool relative value is
$2(.7071067812)/1.5=.9428090416$. Therefore impermanent loss is
$.9428090416-1=-.0571909584$, again $5.71909584\%$ by symmetry with a price
doubling.

## Applied derivation for impermanent loss

The governing quantity is 2 sqrt(p)/(1+p)-1; the scope is inventory and benchmark. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge.

The audit below records the model boundary before arithmetic. A reviewer can therefore distinguish an algebraic identity from an empirical assumption.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice.
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary.
A perturbation check changes one input and records the direction and magnitude of the response.
A data check records source, block or bar timestamp, units, and missing-value policy before estimation.
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration.
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand.
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF.
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability.
