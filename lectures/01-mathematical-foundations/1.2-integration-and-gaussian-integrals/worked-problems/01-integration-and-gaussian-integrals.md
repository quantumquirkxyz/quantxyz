# Worked problem: Gaussian Integration

## Problem

Verify the derivation for `I(a)=∫exp(-a x²)dx`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals].

## Solution

### Object and assumptions

The target is `I(a)=∫exp(-a x²)dx` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

### Derivation

1. Write `I(a)^2=∫∫exp(-a(x²+y²))dxdy`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `x=r cosθ, y=r sinθ`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `I(a)^2=2π∫_0^∞r exp(-ar²)dr`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `I(a)=sqrt(π/a)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `∫_0^∞x exp(-ax²)dx=1/(2a)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-worked-problems-01-integration-and-gaussian-integrals`).

