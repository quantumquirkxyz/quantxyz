# Derivatives and Asset Pricing — References

## Books

- Hull, J. C. Options, Futures, and Other Derivatives. Use for payoffs, conventions, and pricing.
- Wilmott, P., Howison, S., and Dewynne, J. The Mathematics of Financial Derivatives. Use for derivations and PDEs.
- Björk, T. Arbitrage Theory in Continuous Time. Use for martingales and pricing measures.
- Glasserman, P. (2004). Monte Carlo Methods in Financial Engineering. Springer.
- Gatheral, J. (2006). The Volatility Surface. Wiley.

## Papers

- Black, F. and Scholes, M. (1973). The pricing of options and corporate liabilities. Journal of Political Economy, 81(3), 637–654.
- Merton, R. C. (1973). Theory of rational option pricing. Bell Journal of Economics, 4(1), 141–183.
- Dupire, B. (1994). Pricing with a smile. Risk, 7(1), 18–20.

## Documentation

- Repository implementation: ../../../src/quantxyz/pricing/
- Volatility surfaces: ../../../src/quantxyz/volatility_surfaces/
- QuantLib: https://www.quantlib.org/docs.shtml
- NumPy: https://numpy.org/doc/
- Matplotlib: https://matplotlib.org/stable/

A closed-form result is conditional on assumptions. Market calibration requires quotes, conventions, rate/dividend choices, interpolation, bid-ask treatment, and out-of-sample checks.
