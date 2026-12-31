# Worked problem: Gaussian Mle

## Problem

Verify the derivation for \(X_i~N(μ,σ²)\). Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information].

## Solution

### Object and assumptions

The target is \(X_i~N(μ,σ²)\) and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

### Derivation

1. Write \(ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(∂_μℓ=Σ(x_i-μ)/σ²\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(μ̂=x̄\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write \(σ̂²=n⁻¹Σ(x_i-x̄)²\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write \(I_μ=n/σ²\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-worked-problems-01-mle-and-fisher-information`).

