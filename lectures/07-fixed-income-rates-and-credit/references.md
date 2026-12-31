# References

- Brigo, D. and Mercurio, F. *Interest Rate Models — Theory and Practice*. Springer.
- Tuckman, B. and Serrat, A. *Fixed Income Securities*. Wiley.
- Lando, D. *Credit Risk Modeling*. Princeton University Press.

## Study map

Brigo and Mercurio provide the term-structure language needed to distinguish a
discount curve, a forward curve, and a model for the short rate. Tuckman and
Serrat should be used first for cash-flow pricing, duration, convexity, and
curve bootstrapping because those identities expose day-count and compounding
conventions. Lando is the bridge to credit: hazard rates, survival
probabilities, recovery, and dependence must be declared separately from the
risk-free discounting assumption.

For every fixed-income exercise, write down the cash-flow dates, currency,
calendar, day-count rule, compounding convention, and whether the curve is
observed or synthetic. Then test a zero-rate and a flat-rate boundary case.
For credit exercises, also record the recovery convention and whether default
is treated as independent of rates. A curve that prices the calibration
instruments exactly can still produce unstable extrapolation or an
economically incoherent credit surface.

Suggested progression:

1. price a deterministic coupon bond and verify discount-factor monotonicity;
2. compute modified duration and convexity using finite bumps;
3. bootstrap a small synthetic curve and report interpolation choices;
4. derive survival probabilities from a piecewise hazard curve; and
5. stress rates, recovery, and hazard together rather than changing one input
   while silently holding all other conventions fixed.
