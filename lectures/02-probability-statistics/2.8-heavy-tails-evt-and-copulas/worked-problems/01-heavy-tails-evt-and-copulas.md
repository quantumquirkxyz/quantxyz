# Worked problem: Heavy Tails And Copulas

## Problem

Verify the derivation for `P(X>x)≈Cx^{-α}`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas].

## Solution

### Object and assumptions

The target is `P(X>x)≈Cx^{-α}` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

### Derivation

1. Write \(E[X^p]<∞ iff p<α\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(max(X_i)/n^{1/α} has stable scaling\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(u=F_X(x), v=F_Y(y) are uniform\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write \(F_{XY}=C(F_X,F_Y)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write \(α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-worked-problems-01-heavy-tails-evt-and-copulas`).

