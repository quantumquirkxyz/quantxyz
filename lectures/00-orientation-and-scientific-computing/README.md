# 00 — Orientation and scientific computing

This is the zero-to-quant entry point. It establishes the conventions used by
the rest of the curriculum: what is being measured, which probability question
is being asked, how money grows through time, how numerical values are stored,
and how an experiment becomes reproducible evidence. It deliberately uses
synthetic examples; it does not make a market-performance claim.

## Decimal sub-tracks

| ID | Topic | Difficulty |
|---|---|---|
| 0.1 | How quantitative finance works | Foundational |
| 0.2 | Arithmetic, algebra, logarithms, and compounding | Foundational |
| 0.3 | Python, NumPy, vectorization, and floating-point error | Foundational |
| 0.4 | Data manipulation, visualization, and reproducible notebooks | Foundational |

Every sub-track contains a short orientation, a theory note, a fully expanded
worked problem, and an executable notebook when a computation benefits from
code. The required learning sequence is:

1. **0.1** frames pricing, forecasting, and risk as different questions.
2. **0.2** derives simple returns, log returns, discounting, and compounding.
3. **0.3** translates formulas into vectorized Python while making numerical
   error explicit.
4. **0.4** turns data transformations into reproducible tables and figures.

Each mathematical example follows intuition → definitions → assumptions →
derivation → complete numbers → Python parity check → limitations. The
sub-track directories are canonical; the former duplicate root-level note and
notebook have been consolidated into 0.2.
