# Track T01 — Mathematical Foundations

This track develops the mathematical language used by quantitative finance. It is organized as a learning track rather than a software phase: each lecture introduces concepts, derives the formulas, and then points to a practical notebook.

## Learning sequence

1. **Vectors and norms** — represent states, observations, and portfolios.
2. **Matrices and linear systems** — solve equations and understand conditioning.
3. **Quadratic forms and optimization** — express variance and constrained objectives.
4. **Numerical error** — distinguish truncation, rounding, conditioning, and sampling error.

## Prerequisites

You should be comfortable with algebra, functions, derivatives, and basic Python. The notes define the additional notation they use.

## Artifacts

- [Theory note: vectors, matrices, quadratic forms, and conditioning](notes/01-linear-algebra-and-conditioning.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-conditioning-and-portfolio-variance.md)
- [References](references.md)
- [Practical notebook](notebooks/01-linear-algebra-and-conditioning.ipynb)
- [Assets policy](assets/README.md)

## Competence check

After completing the track, you should be able to derive a portfolio variance (w^	opSigma w), solve a small linear system, compute a condition number, and explain why a small residual does not necessarily imply a small solution error.

All numerical examples are synthetic and educational. They are not market evidence.
