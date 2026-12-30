# Transformed Random Variables

## Objective

This note derives transformed random variables from first principles using `X~Uniform(0,1), Y=X²`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Derivation

1. Start with `F_Y(y)=P(X≤sqrt(y))=sqrt(y)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

2. Start with `f_Y(y)=1/(2sqrt(y))`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

3. Start with `E[Y]=∫₀¹x²dx=1/3`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

4. Start with `E[Y²]=∫₀¹x⁴dx=1/5`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

5. Start with `Var(Y)=1/5-1/9=4/45`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Delimited mathematical form

$$\text{Central identity: } F_Y(y)=P(X≤sqrt(y))=sqrt(y)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 41

Re-read `F_Y(y)=P(X≤sqrt(y))=sqrt(y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 47

Re-read `f_Y(y)=1/(2sqrt(y))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 53

Re-read `E[Y]=∫₀¹x²dx=1/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 59

Re-read `E[Y²]=∫₀¹x⁴dx=1/5` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 65

Re-read `Var(Y)=1/5-1/9=4/45` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 71

Re-read `F_Y(y)=P(X≤sqrt(y))=sqrt(y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 77

Re-read `f_Y(y)=1/(2sqrt(y))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 83

Re-read `E[Y]=∫₀¹x²dx=1/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 89

Re-read `E[Y²]=∫₀¹x⁴dx=1/5` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 95

Re-read `Var(Y)=1/5-1/9=4/45` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 101

Re-read `F_Y(y)=P(X≤sqrt(y))=sqrt(y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 107

Re-read `f_Y(y)=1/(2sqrt(y))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 113

Re-read `E[Y]=∫₀¹x²dx=1/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 119

Re-read `E[Y²]=∫₀¹x⁴dx=1/5` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

### Audit 125

Re-read `Var(Y)=1/5-1/9=4/45` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
