# Domain 10 — Portfolio Risk and Backtesting

This track connects portfolio mathematics to the operational realities of execution and crypto/DeFi. It is organized around decisions: what can be held, how risk is measured, how orders become fills, and how protocol-specific risks alter the model.

## Learning sequence

1. **Risk units and returns** — define exposure, P&L, volatility, drawdown, VaR, and expected shortfall.
2. **Covariance and portfolio construction** — move from asset returns to portfolio variance, constraints, factor exposure, and turnover.
3. **Stress and capacity** — distinguish statistical risk from scenario loss and liquidity capacity.
4. **Execution** — model orders, latency, partial fills, fees, slippage, and reconciliation.
5. **Digital assets and DeFi** — add custody, smart-contract, oracle, bridge, stablecoin, liquidation, and governance risks.
6. **Risk controls** — define limits, kill switches, escalation, and evidence requirements.

## Artifacts

- [Portfolio risk mathematics](notes/01-portfolio-risk-mathematics.md)
- [Execution and transaction costs](notes/02-execution-and-transaction-costs.md)
- [Crypto and DeFi risk](notes/03-crypto-and-defi-risk.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-portfolio-risk-and-transaction-costs.md)
- [References](references.md)
- [Practical notebook](notebooks/portfolio-risk-execution-and-defi.ipynb)
- [Assets policy](assets/README.md)

Every numerical example is synthetic and research-only.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [10.1 — diversification math](10.1-diversification-math/)
- [10.2 — markowitz kkt and tangency](10.2-markowitz-kkt-and-tangency/)
- [10.3 — black litterman erc and hrp](10.3-black-litterman-erc-and-hrp/)
- [10.4 — kelly and fractional kelly](10.4-kelly-and-fractional-kelly/)
- [10.5 — var cvar drawdowns and stress](10.5-var-cvar-drawdowns-and-stress/)
- [10.6 — event ledger latency and fees](10.6-event-ledger-latency-and-fees/)
- [10.7 — sharpe psr dsr pbo and capacity](10.7-sharpe-psr-dsr-pbo-and-capacity/)
