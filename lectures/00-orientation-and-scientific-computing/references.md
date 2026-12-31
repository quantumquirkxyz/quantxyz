# Domain 00 reference library

These sources support the bridge from financial vocabulary to reproducible
numerical work. Read the listed sections while executing the notebooks: the
purpose is to connect an implementation choice to a documented assumption.

## Core references

| Source | Why it matters here | Use in the track |
|---|---|---|
| McKinney, *Python for Data Analysis* | Practical patterns for tabular transformation, missing values, time indexes, and group operations. | 0.3--0.4: implement a time-indexed return and aggregation pipeline. |
| Higham, *Accuracy and Stability of Numerical Algorithms* | Defines conditioning, rounding, cancellation, and forward versus backward error. | 0.3: explain why a small numerical residual is not automatically economically small. |
| Higham, *An Introduction to Financial Option Valuation* | Connects compounding, discounting, payoffs, and numerical valuation with explicit conventions. | 0.1--0.2: distinguish a cash-flow identity from a pricing assumption. |
| Wasserman, *All of Statistics* | Supplies the probability and sampling vocabulary needed to describe uncertainty. | Bridge to Domain 02: define an estimand before computing a statistic. |
| NumPy documentation | Defines array broadcasting, dtypes, random generators, and reduction semantics used by the notebooks. | 0.3: reproduce seeded calculations with explicit shapes and units. |
| pandas documentation | Defines timestamp handling, alignment, rolling windows, and missing-data behavior. | 0.4: build a point-in-time-safe transformation with a declared timezone. |

## Reading protocol

1. Read the notebook objective and identify the quantity being estimated.
2. Consult the relevant reference before selecting an API or numerical operation.
3. Record units, sampling frequency, timestamp convention, and seed in the
   notebook metadata.
4. Re-run the notebook from a clean kernel and compare assertions with the
   worked problem.

The examples are synthetic. None of these references, by itself, implies that
a strategy has a profitable live edge.
