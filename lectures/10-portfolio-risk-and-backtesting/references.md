# References — Track 07

## Core books and papers

- Alexander, C. *Market Risk Analysis*. Applied framework for volatility, correlation, VaR, and stress.
- Acerbi, C., & Tasche, D. (2002). “On the Coherence of Expected Shortfall.” *Journal of Banking & Finance*, 26(7), 1487–1503.
- Almgren, R., & Chriss, N. (2001). “Optimal Execution of Portfolio Transactions.” *Journal of Risk*, 3(2), 5–39.
- Narayanan, A. et al. *Bitcoin and Cryptocurrency Technologies*. Princeton University Press.
- Antonopoulos, A. M., & Wood, G. *Mastering Ethereum*. O’Reilly; consult the official licensing status before redistribution.

## Official and primary digital resources

- BIS, [The crypto ecosystem: key elements and risks](https://www.bis.org/publications/crypto-ecosystem-key-elements-and-risks).
- BIS, [Cryptocurrencies and decentralised finance](https://www.bis.org/publications/paper-156-cryptocurrencies-and-decentralised-finance-functions-and-financial-stability-implications).
- BIS FSI, [Financial stability risks of decentralised finance](https://www.bis.org/publications/fsi-summary-financial-stability-risks-decentralised-finance-executive-summary).
- QuantLib, [official documentation](https://www.quantlib.org/docs.shtml), for pricing and risk-engineering interfaces.
- scikit-learn and statsmodels resources listed in Track 06 for validation and time-series modelling.

## Repository linkage

- Portfolio APIs: `src/quantxyz/portfolio`.
- Execution APIs: `src/quantxyz/backtesting`.
- Crypto risk metadata: `src/quantxyz/crypto`.
- Research protocols: `research/portfolio/README.md` and `research/backtests/README.md`.
- Notebook: `notebooks/portfolio-risk-execution-and-defi.ipynb`.

## Limitations

Synthetic calculations do not model venue-specific order books, funding, gas, MEV, bridge failure, custody, or legal constraints. Protocol-specific research requires primary data, code audit evidence, and an explicit threat model.
