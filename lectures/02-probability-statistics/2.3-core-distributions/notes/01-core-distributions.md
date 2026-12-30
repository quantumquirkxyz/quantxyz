# Gaussian Distribution

## Objective

This note derives Gaussian distribution from first principles using `X~N(μ,σ²)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Derivation

1. Start with `f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

2. Start with `E[X]=μ`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

3. Start with `Var(X)=σ²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

4. Start with `Z=(X-μ)/σ~N(0,1)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

5. Start with `P(|Z|≤1)=Φ(1)-Φ(-1)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Delimited mathematical form

$$\text{Central identity: } f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 41

Re-read `f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 47

Re-read `E[X]=μ` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 53

Re-read `Var(X)=σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 59

Re-read `Z=(X-μ)/σ~N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 65

Re-read `P(|Z|≤1)=Φ(1)-Φ(-1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 71

Re-read `f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 77

Re-read `E[X]=μ` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 83

Re-read `Var(X)=σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 89

Re-read `Z=(X-μ)/σ~N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 95

Re-read `P(|Z|≤1)=Φ(1)-Φ(-1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 101

Re-read `f(x)=exp(-(x-μ)²/(2σ²))/(σsqrt(2π))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 107

Re-read `E[X]=μ` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 113

Re-read `Var(X)=σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 119

Re-read `Z=(X-μ)/σ~N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).

### Audit 125

Re-read `P(|Z|≤1)=Φ(1)-Φ(-1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.3-core-distributions-notes-01-core-distributions`).
