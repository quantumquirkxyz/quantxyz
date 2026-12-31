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

$$
\Delta \approx \frac{V(S+h)-V(S-h)}{2h},\qquad
\Gamma \approx \frac{V(S+h)-2V(S)+V(S-h)}{h^2}.
$$

The implementation defines theta as $\partial V/\partial T$, with increasing
time-to-maturity. A desk reporting convention often uses $-\partial V/\partial
T$; the sign must therefore be converted explicitly before comparison.

## Research workflow

The study is organized as a pricing-to-risk chain:

1. **Contract definition:** freeze spot, strike, maturity, rate, carry,
   volatility, settlement, and units before running the calculation.
2. **Pricing identity:** compare Black--Scholes values with put--call parity
   and intrinsic-value bounds. A parity failure is a convention or code error,
   not a signal.
3. **Sensitivity verification:** calculate delta and gamma analytically and
   with central bumps. Report the error as a function of bump size because a
   very small bump can amplify floating-point cancellation.
4. **Surface diagnostics:** check monotonicity, convexity in strike, and
   calendar consistency on the finite grid. These are necessary conditions,
   not a proof of global absence of arbitrage.
5. **Hedge attribution:** if a path simulation is added, decompose P&L into
   delta, gamma, theta, financing, transaction costs, and residual terms. Do
   not call the residual model risk without testing the decomposition against
   a known path.

## Data and model-risk boundaries

Market quotes require point-in-time timestamps, venue and contract identifiers,
bid/ask or mid convention, stale-quote handling, and an explicit interpolation
rule. A volatility surface fitted to the same observations used for evaluation
is not an independent test. The repository's synthetic examples are intended
to validate mathematics and software contracts; they do not establish a
tradable volatility edge or production hedging accuracy.

## Reproducible report checklist

The final report should include the configuration hash, source revision, seed,
number of grid points, analytic and finite-difference formulas, tolerance,
static-arbitrage diagnostics, and all failed cases. Preserve failed cases in
the report. Silent clipping, extrapolation, or hand-tuned bumps changes the
estimand and invalidates comparison with the preregistered protocol.
