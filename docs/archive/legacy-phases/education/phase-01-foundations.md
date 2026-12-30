# Phase 1 — Foundations: Numerical and Statistical Reasoning

## Learning objective

Build the ability to distinguish mathematical approximation error, sampling error, and implementation error before using a model in finance.

## Monte Carlo estimator

For independent draws (X_1,ldots,X_n) with finite variance, estimate (mu=E[X]) by

[
hatmu_n=
rac1nsum_{i=1}^n X_i,qquad
operatorname{SE}(hatmu_n)=
rac{s_n}{sqrt n},
]

where (s_n^2=(n-1)^{-1}sum_i(X_i-hatmu_n)^2). The central limit theorem motivates the approximate interval (hatmu_npm z_{1-alpha/2}s_n/sqrt n), but the interval is not a guarantee: dependence, heavy tails and a poor normal approximation invalidate the simple interpretation.

Doubling (n) reduces the standard error by (1/sqrt2), not by one half. Therefore an order-of-magnitude reduction in standard error requires approximately one hundred times as many independent draws.

## Conditioning

For a linear solve (Ax=b), perturbations in (A) or (b) can be amplified by the condition number. A large condition number is a property of the problem, not automatically a bug in the solver. The numerical report must separate:

1. input perturbation;
2. floating-point round-off;
3. algorithmic approximation;
4. statistical uncertainty.

## Constrained quadratic optimization

A basic portfolio-style problem is

[
min_w
rac12w^	\top\Sigma w-c^	op w
quad\text{subject to}quad Awle b,; Ew=d.
]

The matrix (Sigma) must be symmetric positive semidefinite for a convex quadratic objective. The implementation must report infeasibility rather than silently relaxing constraints. A valid result is checked by constraint residuals and objective consistency, not merely by solver termination.

## Reproducible exercise

Run the Phase 1 project demo with a fixed seed. Change only the seed and compare the estimate and confidence interval. Then increase the sample size by a factor of four and verify that the observed standard error is expected to shrink by roughly a factor of two, subject to sampling noise. This is a diagnostic exercise, not an empirical market result.

## Competence check

Explain why a confidence interval becoming narrower with (n) does not prove that the model is correct. Give one example where bias remains while variance decreases.
