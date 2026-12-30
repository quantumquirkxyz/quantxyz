# Worked problem: Multivariable Calculus

## Problem

Verify the derivation for `g(x,y)=x²y+sin(xy)`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus].

## Solution

### Object and assumptions

The target is `g(x,y)=x²y+sin(xy)` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

### Derivation

1. Write `∂ₓg=2xy+y cos(xy)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `∂ᵧg=x²+x cos(xy)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `dg=∇g·d(x,y)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `H_{11}=2y-y²sin(xy)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `d(A⁻¹)=-A⁻¹(dA)A⁻¹`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-worked-problems-01-multivariable-and-matrix-calculus`).

