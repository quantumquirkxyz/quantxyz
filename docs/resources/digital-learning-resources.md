# Digital Learning Resources

This catalogue complements the private Google Drive reading library. It prioritizes official course pages, documentation, and instructor/provider channels. Availability, pricing, and course schedules can change; verify them before planning study.

## Courses and lecture series

| Resource | Format | Roadmap phases | Why it belongs |
|---|---|---:|---|
| [MIT OCW 18.642 — Topics in Mathematics with Applications in Finance](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/) | Open course with lectures and materials | 1–4 | Connects linear algebra, probability, statistics, stochastic processes, numerical methods, and finance applications. This is the updated MIT version of the earlier 18.S096 course. |
| [MIT OCW 15.450 — Analytics of Finance](https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/) | Open course syllabus and materials | 2, 4–6 | Covers stochastic-calculus derivatives pricing, dynamic optimization, and financial econometrics. It assumes calculus, probability, statistics, and basic programming. |
| [Coursera — Financial Engineering and Risk Management Specialization](https://www.coursera.org/specializations/financialengineering) | Structured online specialization | 4–6 | Covers derivatives, asset allocation, portfolio optimization, computational pricing, calibration, and algorithmic-trading applications. Access and assessment terms may require enrollment. |
| [Coursera — Introduction to Financial Engineering and Risk Management](https://www.coursera.org/learn/financial-engineering-intro) | Course | 1, 4 | Provides a bridge from probability and optimization to fixed income, options, binomial models, and Black–Scholes. |
| [QuantNet online courses](https://quantnet.com/courses/) | Paid, feedback-oriented courses | 1, 4, 7 | Offers Python/C++ and options-pricing courses with applied assignments. Use when structured feedback is more valuable than another textbook. |
| [QuantNet MFE reading list](https://quantnet.com/threads/master-reading-list-for-quants-mfe-financial-engineering-students.535/) | Curated reading guide | 1–7 | Useful for sequencing prerequisites and identifying canonical texts; treat it as a secondary recommendation source, not a primary technical authority. |

## Video and YouTube resources

| Resource | Format | Roadmap phases | Use |
|---|---|---:|---|
| [MIT OCW 18.642 Week 14](https://www.ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/pages/week-14/) | Lecture page with video and slides | 2, 4 | Stochastic calculus, Brownian motion, Itô integrals, Itô’s formula, PDEs, and Black–Scholes derivation. |
| [MIT OCW Lecture 24 — Stochastic Calculus](https://www.youtube.com/watch?v=5cruqmIF6l0) | Official MIT OpenCourseWare YouTube lecture | 2, 4 | Video treatment of Brownian motion, Itô calculus, and financial applications. Use the accompanying slides and exercises where available. |
| [MIT OpenCourseWare finance channel](https://www.youtube.com/@mitocw) | Official provider channel | 1–8 | Search within the verified MIT channel for the complete 18.642 lecture series rather than relying on unofficial reuploads. |

## Official software and technical platforms

| Resource | Phases | Why it is needed |
|---|---:|---|
| [SciPy Optimize](https://docs.scipy.org/doc/scipy/reference/optimize.html) | 1, 4, 6 | Numerical optimization and root-finding reference for constrained problems and calibration. |
| [SciPy Statistics](https://docs.scipy.org/doc/scipy/reference/stats.html) | 1, 5, 6 | Statistical distributions and inference APIs used for cross-checks and educational implementations. |
| [QuantLib documentation](https://www.quantlib.org/docs.shtml) | 2, 4, 6 | Reference ecosystem for yield curves, derivatives, calibration, and numerical finance. Use it as a comparison target, not a replacement for mathematical reasoning. |
| [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) | 5 | Baseline machine-learning estimators, preprocessing, model selection, and evaluation documentation. Time-series splits must still respect the repository’s leakage policy. |
| [statsmodels User Guide](https://www.statsmodels.org/stable/user-guide.html) | 5, 6 | Econometric models, time-series methods, statistical tests, and diagnostics. |
| [Jupyter documentation](https://docs.jupyter.org/en/latest/) | 1–8 | Reproducible interactive computation; notebooks must be executed from a clean environment and paired with scripts or captured outputs where appropriate. |

## Recommended sequence

1. Use MIT 18.642 for the mathematical-to-finance bridge.
2. Use the Drive books for rigorous probability, stochastic calculus, statistics, and numerical analysis.
3. Use MIT 15.450 and the derivatives resources for pricing and dynamic optimization.
4. Use the microstructure and execution papers before working with order-book data.
5. Use Coursera/QuantNet selectively for guided implementation and feedback.
6. Use official software documentation to validate API behavior, not to replace derivations.
7. Produce a tested repository artifact after each study block.

## Evaluation rule

Courses, videos, and platforms are learning resources. They do not count as phase evidence until the corresponding concept is implemented, tested, documented, and—when empirical—reproduced under a declared research protocol.
