# 00 — Orientation and scientific computing

This is the zero-to-quant entry point. It assumes only high-school arithmetic
and algebra. The track explains quantitative questions, money through time,
Python numbers, and reproducible evidence. All examples are synthetic.

## Ordered sub-tracks

| ID | Topic | Suggested study time | Outcome |
|---|---|---:|---|
| [0.1](0.1-how-quant-finance-works/) | How quantitative finance works | 45–60 min | Distinguish pricing, forecasting, risk, and execution questions |
| [0.2](0.2-arithmetic-algebra-logarithms-and-compounding/) | Arithmetic, algebra, logs, and compounding | 60–90 min | Compute returns, discount factors, and continuously compounded values |
| [0.3](0.3-python-numpy-floating-point/) | Python, NumPy, and floating-point error | 60–90 min | Translate formulas into cautious vectorized code |
| [0.4](0.4-pandas-plotting-research/) | Tables, plots, and notebooks | 60–90 min | Build reproducible tables and figures |

Read the sub-tracks in numerical order. Root files such as `references.md` and
`notebooks/README.md` describe the domain; each numbered folder contains the
specific lesson, worked problem, and notebook for that stop.

## Jupyter and VS Code

From the repository root, create and activate a virtual environment, install
the notebook extra, and run:

```bash
jupyter lab lectures/00-orientation-and-scientific-computing/
```

In VS Code, install the Python and Jupyter extensions, choose the `.venv`
interpreter, and run cells from top to bottom. A saved output is useful only
when inputs, seed, units, and software assumptions are recorded.

## Small LaTeX glossary

| Symbol | Meaning |
|---|---|
| `\sum` | Sum a sequence of terms |
| `\prod` | Multiply a sequence of terms |
| `\int` | Accumulate a continuously varying quantity |
| `\partial` | Partial derivative with respect to one variable |
| `\mathbb{E}` | Expected value, or probability-weighted average |
| `\mathbb{P}` | Probability under the physical/statistical measure |
| `\mathbb{Q}` | Risk-neutral pricing measure in a pricing model |
| `\sigma` | Volatility parameter in many models |
| `\mu` | Mean, drift, or expected-return parameter depending on context |
| `\Delta` | A finite change or option delta, depending on context |
| `\nabla` | Vector of partial derivatives |
| `\approx` | Approximately equal |

## Next domain

When you can explain compounding, read a table, make a plot, and distinguish a
rounding error from a conceptual error, continue to [01 — Mathematical
Foundations](../01-mathematical-foundations/README.md). Domain 01 teaches
derivatives explicitly; prior calculus is helpful but not required.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [0.1 — how quant finance works](0.1-how-quant-finance-works/)
- [0.2 — algebra exponentials logs compounding](0.2-algebra-exponentials-logs-compounding/)
- [0.3 — python numpy floating point](0.3-python-numpy-floating-point/)
- [0.4 — pandas plotting research](0.4-pandas-plotting-research/)
