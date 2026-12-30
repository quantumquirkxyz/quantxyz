# Worked problem: Linear Odes

## Problem

Verify the derivation for `x'(t)=-κx(t), x(0)=x₀`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems].

## Solution

### Object and assumptions

The target is `x'(t)=-κx(t), x(0)=x₀` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

### Derivation

1. Write `x(t)=x₀exp(-κt)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write `x(t+Δ)=exp(-κΔ)x(t)`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `τ=1/κ`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `d(x²)/dt=-2κx²`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `Euler: x_{n+1}=(1-κΔt)x_n`.
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-worked-problems-01-odes-and-dynamical-systems`).

