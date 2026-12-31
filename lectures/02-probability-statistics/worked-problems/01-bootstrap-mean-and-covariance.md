# Worked problem: Paired Bootstrap Covariance

## Problem

Verify the derivation for \(X=(1,2,4), Y=(2,1,5)\). Show the estimand, assumptions, substitutions, and a sanity check [lesson lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance].

## Solution

### Object and assumptions

The target is \(X=(1,2,4), Y=(2,1,5)\) and all inputs are synthetic for auditability.
The calculation verifies an identity; it is not empirical evidence or a trading recommendation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Use one domain, unit, sign, and sample-divisor convention throughout (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

### Derivation

1. Write \(x̄=7/3 and ȳ=8/3\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

2. Write \(s_xy=Σ(x_i-x̄)(y_i-ȳ)/(n-1)=5/3\).
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

3. Write `resample paired rows`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

4. Write `recompute both means per replicate`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

5. Write `percentile intervals use empirical quantiles`.
   Identify every input term before applying the operation (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
   Simplify after recording the intermediate expression.
   Check sign, scale, boundary, and units.

### Independent check

Recompute the final value by direct substitution, summation, matrix multiplication, or quadrature as appropriate (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Agreement to the stated precision validates the arithmetic, not the model assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

### Sensitivity

Perturb one input and use the derivative, monotonicity, or probability ratio to predict the direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute if the perturbation crosses a domain boundary (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

### Limitation

The result is conditional on the stated object and assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
It does not establish consistency, forecastability, liquidity, capacity, or live performance (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

### Competence check

Repeat without the intermediate lines and identify the most fragile assumption in financial data (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

The final value is conditional on the stated domain and information set (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Recompute the intermediate term before changing any parameter (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
Document the perturbation and compare it with the predicted direction (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).
A numerical agreement does not relax the analytical assumptions (lesson `lectures-02-probability-statistics-worked-problems-01-bootstrap-mean-and-covariance`).

