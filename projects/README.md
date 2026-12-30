# Project-based zero-to-quant path

Projects turn theory into bounded, falsifiable research systems. Every guided
project has a research question, math walkthrough, data contract, Python
implementation, test, notebook, limitations, and extensions.

~~~mermaid
flowchart LR
    B[Beginner foundations] --> I[Intermediate models]
    I --> A[Advanced systems]
    A --> C[Portfolio capstone]
~~~

## Guided sequence

| Level | Project | Bridge |
|---|---|---|
| Beginner | [Compound growth and bond pricer](beginner-compound-growth-and-bond-pricer/README.md) | 00, 07.1 |
| Beginner | [Probability and Monte Carlo](beginner-probability-and-monte-carlo-lab/README.md) | 02, 04.6 |
| Intermediate | [Binomial, BSM, and IV smile](intermediate-binomial-vs-bsm-and-iv-smile/README.md) | 06 |
| Intermediate | [GARCH and cointegration](intermediate-garch-vol-and-cointegration-pairs/README.md) | 08 |
| Advanced | [LOB replay and execution](advanced-lob-replay-and-almgren-chriss-execution/README.md) | 05 |
| Advanced | [Purged factor and HRP backtest](advanced-purged-ml-factor-and-hrp-backtest/README.md) | 09, 10 |

## Project contract

Before coding, state the hypothesis, instrument universe, data source or
synthetic generator, units, signal, costs, validation split, risk controls,
failure modes, and reproduction command. A successful run proves that the
implementation obeyed its contract; it does not prove a live trading edge.

See the [30+ ideas catalog](project-ideas-catalog.md) for extensions organized
by difficulty and quant role.
