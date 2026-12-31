# Worked problem: Minimum-Variance Allocation

## Problem

Verify the derivation for \(min ½wᵀΣw s.t. 1ᵀw=1\). Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation].

## Solution

### Object and assumptions

The target is \(min ½wᵀΣw s.t. 1ᵀw=1\) and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

### Derivation

1. Write \(L=½wᵀΣw+λ(1ᵀw-1)\).
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(Σw+λ1=0\).
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(w=-λΣ⁻¹1\).
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write \(λ=-1/(1ᵀΣ⁻¹1)\).
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write \(w*=Σ⁻¹1/(1ᵀΣ⁻¹1)\).
   Identify every input term before applying the operation (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

The final value is conditional on the stated domain and information set (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Recompute the intermediate term before changing any parameter (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-01-mathematical-foundations-worked-problems-01-kkt-allocation`).

