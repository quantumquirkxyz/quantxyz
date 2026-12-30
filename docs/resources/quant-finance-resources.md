# Quant Finance Resource Catalogue

This catalogue maps verified resources to the repository phases. A resource is a learning input, not evidence that a strategy works. Empirical claims still require a protocol, versioned data, cost model, and independent reproduction.

## How to use this catalogue

Read in dependency order. For every study, record the exact edition, lecture, paper version, or documentation version used. Prefer primary sources for mathematical or empirical claims. Do not copy copyrighted books or course material into this repository; record citations and implement original exercises.

| Resource | Type | Phase | Why it is needed | Verification |
|---|---|---:|---|---|
| MIT OpenCourseWare, *Topics in Mathematics with Applications in Finance* (18.S096, Fall 2013) | Course | 1–4 | Connects linear algebra, probability, statistics, stochastic processes, numerical methods, Black–Scholes, VaR, volatility, Itô and Girsanov; includes a final-paper workflow. | Official MIT OCW syllabus: https://www.ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/syllabus/ |
| MIT OpenCourseWare, *Analytics of Finance* (15.450, Fall 2010) | Course | 2, 4–6 | Covers derivatives pricing, stochastic calculus, dynamic optimization, financial econometrics, risk-neutral pricing, interest rates and dynamic portfolio choice. | Official MIT OCW syllabus: https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/ |
| MIT OpenCourseWare, *Advanced Stochastic Processes* (15.070J, Fall 2013) | Course | 1–2 | Provides the measure-theoretic probability, martingale, Brownian-motion and Itô-calculus bridge required before advanced stochastic finance. | Official MIT OCW syllabus: https://www.ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/pages/syllabus/ |
| SciPy Optimize documentation | Official documentation | 1 | Documents numerical optimization APIs and solver assumptions used by the implementation layer. | https://docs.scipy.org/doc/scipy/reference/optimize.html |
| SciPy Statistics documentation | Official documentation | 1, 5–6 | Documents statistical distributions, tests and estimation utilities; useful for checking conventions against the project’s own primitives. | https://docs.scipy.org/doc/scipy/reference/stats.html |
| QuantLib documentation | Official documentation/software | 2, 4 | Reference implementation ecosystem for term structures, derivatives, calibration and numerical finance. It is a comparison target, not a substitute for understanding assumptions. | https://www.quantlib.org/docs.shtml |
| Cont, Kukanov & Stoikov, “The Price Impact of Order Book Events” | Research paper | 3 | Formalizes the relation between order-book event imbalance and short-horizon price impact; use for hypothesis design and limitations. | arXiv record: https://arxiv.org/abs/1011.6402 |
| Weber & Rosenow, “Order book approach to price impact” | Research paper | 3 | Studies price impact through order-book structure and motivates event-level microstructure diagnostics. | arXiv record: https://arxiv.org/abs/cond-mat/0311457 |
| Farmer et al., “What really causes large price changes?” | Research paper | 3 | Connects large price moves to liquidity/order-book mechanisms; useful for distinguishing volatility from liquidity explanations. | arXiv record: https://arxiv.org/abs/cond-mat/0312703 |

## Core books and monographs

The following are canonical study references named by the roadmap or widely used in quantitative-finance curricula. The repository records them as bibliographic inputs; it does not reproduce their content.

| Reference | Phase | Role |
|---|---:|---|
| Steven E. Shreve, *Stochastic Calculus for Finance II: Continuous-Time Models* | 1–4 | Measure-aware probability, martingales, Brownian motion, Itô calculus and pricing foundations. |
| John C. Hull, *Options, Futures, and Other Derivatives* | 3–4 | Market conventions, no-arbitrage, derivatives, Greeks, volatility and risk-management conventions. |
| J. Michael Steele, *Stochastic Calculus and Financial Applications* | 2–4 | A rigorous bridge from stochastic calculus to financial applications. |
| Ruey S. Tsay, *Analysis of Financial Time Series* | 5 | Time-series dependence, volatility models and empirical finance workflows. |
| Marcos López de Prado, *Advances in Financial Machine Learning* | 5–7 | Practical leakage and validation topics; every heuristic must be checked against the repository’s formal protocol. |
| Philippe Jorion, *Value at Risk* | 6 | Market-risk measurement, VaR conventions and stress-risk framing. |
| David G. Luenberger, *Investment Science* | 6 | Portfolio construction, optimization and decision-making foundations. |
| Ernest P. Chan, *Algorithmic Trading* | 5–7 | Research and execution workflow examples; examples are not proof of live profitability. |
| Sheldon Ross, *A First Course in Probability* | 01–02 | Accessible probability foundations before measure-theoretic probability. |
| Paul Wilmott, *Introduces Quantitative Finance* | 03–06 | Intuitive bridge from market questions to stochastic models and derivatives. |
| Mark Joshi, *The Concepts and Practice of Mathematical Finance* | 03–07 | Practical mathematical-finance derivations and implementation conventions. |
| Yves Hilpisch, *Python for Finance* | 00, 04, 08–12 | Python-based numerical experiments, data handling, and reproducible finance workflows. |
| Robert Carver, *Systematic Trading* | 08–10 | Research design, forecasts, position sizing, portfolio construction, and trading costs. |
| Lech A. Grzelak, *Computational Finance* lecture material | 03–06 | Open computational-finance lectures connecting stochastic models, numerics, and Python. |

## Verified open-access course bridges

| Resource | Stage | Why it is useful | Canonical source |
|---|---:|---|---|
| MIT OpenCourseWare, 15.401 Finance Theory I | 05, 07 | Introduces markets, valuation, risk, and corporate-finance intuition before advanced mathematics. | [MIT OCW course page](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/) |
| MIT OpenCourseWare, 18.642 Topics in Mathematics with Applications in Finance | 01–06 | Connects mathematical foundations to stochastic processes, pricing, and applications. | [MIT OCW course page](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2012/) |
| Stanford EE364A Convex Optimization | 01, 10 | Gives the formal language for convex objectives, constraints, duality, and portfolio optimization. | [Stanford course page](https://web.stanford.edu/class/ee364a/) |

The book entries are bibliographic recommendations; the open-course links are
official institutional pages. Check the edition and access date before citing
any resource in a research artifact.

## Resource-use policy

- Record edition, chapter/lecture and access date in a paper or protocol when a claim depends on a resource.
- Use official documentation for API behavior and cite a primary paper for empirical microstructure claims.
- Treat textbooks as pedagogical references, not as evidence for a current market edge.
- Do not add paywalled PDFs, copied lecture notes or unlicensed datasets to the repository.
