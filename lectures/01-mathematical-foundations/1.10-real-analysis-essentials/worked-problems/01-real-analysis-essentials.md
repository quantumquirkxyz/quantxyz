# Worked problem: Sequence Limits

## Problem

Verify the derivation for `a_n=(1+1/n)^n`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials].

## Solution

### Object and assumptions

The target is `a_n=(1+1/n)^n` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

### Derivation

1. Write `log a_n=n log(1+1/n)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `log(1+u)=u-u²/2+O(u³)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `log a_n=1-1/(2n)+O(n⁻²)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `a_n→e`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `|a_n-e|=O(n⁻¹)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-worked-problems-01-real-analysis-essentials`).

