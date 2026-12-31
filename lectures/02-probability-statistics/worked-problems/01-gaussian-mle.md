# Worked problem: Gaussian Likelihood

## Problem

Verify the derivation for \(x=(1,2,4)\). Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-worked-problems-01-gaussian-mle].

## Solution

### Object and assumptions

The target is \(x=(1,2,4)\) and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

### Derivation

1. Write \(ℓ=-3/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(∂_μℓ=0 implies μ̂=7/3\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(σ̂²=n⁻¹Σ(x_i-x̄)²=7/3\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `n-1 gives an unbiased variance estimator`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `Hessian is negative at the interior optimum`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-gaussian-mle`).

