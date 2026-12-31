# Worked problem: Mgfs And Clt

## Problem

Verify the derivation for \(X_i iid with mean μ and variance σ²\). Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt].

## Solution

### Object and assumptions

The target is \(X_i iid with mean μ and variance σ²\) and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

### Derivation

1. Write \(M_X(t)=E[e^{tX}]\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(M'_X(0)=μ and M''_X(0)=E[X²]\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(M_{ΣX_i}(t)=M_X(t)^n\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write \(Z_n=(ΣX_i-nμ)/(σsqrt(n))\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write \(Z_n⇒N(0,1)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-worked-problems-01-mgf-cf-and-clt`).

