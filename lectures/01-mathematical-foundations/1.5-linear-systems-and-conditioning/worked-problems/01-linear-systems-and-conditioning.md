# Worked problem: Linear Systems

## Problem

Verify the derivation for `A=[[2,1],[1,3]], b=(1,2)`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning].

## Solution

### Object and assumptions

The target is `A=[[2,1],[1,3]], b=(1,2)` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

### Derivation

1. Write `det(A)=5`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `A⁻¹=1/5[[3,-1],[-1,2]]`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `x=A⁻¹b=(1/5,3/5)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `κ₂(A)=||A||₂||A⁻¹||₂`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `δx≈A⁻¹(δb-δAx)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-worked-problems-01-linear-systems-and-conditioning`).

