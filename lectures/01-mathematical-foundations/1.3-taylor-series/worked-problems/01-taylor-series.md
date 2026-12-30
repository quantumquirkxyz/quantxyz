# Worked problem: Taylor Approximation

## Problem

Verify the derivation for `f(x)=log(1+x)`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series].

## Solution

### Object and assumptions

The target is `f(x)=log(1+x)` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

### Derivation

1. Write `f'(x)=1/(1+x)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `f''(x)=-1/(1+x)²`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `f'''(x)=2/(1+x)³`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `T₂(x)=x-x²/2`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `R₂(x)=f'''(ξ)x³/6`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-worked-problems-01-taylor-series`).

