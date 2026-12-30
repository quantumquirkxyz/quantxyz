# Phase 4 derivatives research slice

This directory records the next reproducible derivatives study: verify the
relationship between instrument conventions, discounting, implied-volatility
surfaces, and numerical Greeks.

## Scope

The implementation provides typed research interfaces for European options,
flat discount curves, grid volatility surfaces, necessary static-arbitrage
diagnostics, and central finite-difference Greek checks. It intentionally does
not claim calibrated market surfaces, global arbitrage-freedom, or production
risk accuracy.

## Required study protocol

1. Fix the spot, strike grid, maturity grid, rate convention, carry convention,
   volatility input, bump sizes, and numerical tolerances in a versioned
   configuration.
2. Price each grid point with the analytical Black–Scholes implementation.
3. Compare finite-difference delta and gamma with analytical sensitivities;
   report absolute and relative error, including bump-size sensitivity.
4. Run `diagnose_static_arbitrage` and preserve every diagnostic result. A
   passing finite grid is only a necessary-condition check.
5. Record the source of any market quotes, timestamp semantics, interpolation
   rule, and whether the data may be redistributed.
6. Treat failures as research findings. Do not repair a surface silently by
   clipping or extrapolating values.

## Mathematical conventions

For a price function (V(S, \sigma, T, r)), the central-difference estimates
are

\[
\Delta \approx \frac{V(S+h)-V(S-h)}{2h},\qquad
\Gamma \approx \frac{V(S+h)-2V(S)+V(S-h)}{h^2}.
\]

The implementation defines theta as \(\partial V/\partial T\), with increasing
time-to-maturity. A desk reporting convention often uses \(-\partial V/\partial
T\); the sign must therefore be converted explicitly before comparison.
