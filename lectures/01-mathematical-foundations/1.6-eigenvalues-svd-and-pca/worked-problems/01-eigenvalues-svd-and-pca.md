# Worked problem: Eigenvalues, Svd, And Pca

## Problem

Verify the derivation for `X=diag(2,1)`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca].

## Solution

### Object and assumptions

The target is `X=diag(2,1)` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

### Derivation

1. Write `XᵀX=diag(4,1)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `σ₁=2, σ₂=1`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `v₁=(1,0), v₂=(0,1)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `λ₁=4/3 for XᵀX/3`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `X₁=σ₁u₁v₁ᵀ`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-worked-problems-01-eigenvalues-svd-and-pca`).

