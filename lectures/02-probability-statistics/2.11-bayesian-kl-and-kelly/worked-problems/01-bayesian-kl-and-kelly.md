# Worked problem: Bayes, Kl, And Kelly

## Problem

Verify the derivation for `Bernoulli p with odds b`. Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly].

## Solution

### Object and assumptions

The target is `Bernoulli p with odds b` and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

### Derivation

1. Write `posterior∝likelihood×prior`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(D_KL(P||Q)=Σp_i log(p_i/q_i)≥0\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write \(g(f)=p log(1+bf)+(1-p)log(1-f)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write \(g'(f)=pb/(1+bf)-(1-p)/(1-f)\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write \(f*=((1+b)p-1)/b\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-worked-problems-01-bayesian-kl-and-kelly`).

