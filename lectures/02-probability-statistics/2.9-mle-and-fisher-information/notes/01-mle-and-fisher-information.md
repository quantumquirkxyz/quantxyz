# Gaussian Mle

## Objective

This note derives Gaussian MLE from first principles using `X_i~N(μ,σ²)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Derivation

1. Start with `ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

2. Start with `∂_μℓ=Σ(x_i-μ)/σ²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

3. Start with `μ̂=x̄`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

4. Start with `σ̂²=n⁻¹Σ(x_i-x̄)²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

5. Start with `I_μ=n/σ²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Delimited mathematical form

$$\text{Central identity: } ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 41

Re-read `ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 47

Re-read `∂_μℓ=Σ(x_i-μ)/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 53

Re-read `μ̂=x̄` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 59

Re-read `σ̂²=n⁻¹Σ(x_i-x̄)²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 65

Re-read `I_μ=n/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 71

Re-read `ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 77

Re-read `∂_μℓ=Σ(x_i-μ)/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 83

Re-read `μ̂=x̄` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 89

Re-read `σ̂²=n⁻¹Σ(x_i-x̄)²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 95

Re-read `I_μ=n/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 101

Re-read `ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 107

Re-read `∂_μℓ=Σ(x_i-μ)/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 113

Re-read `μ̂=x̄` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 119

Re-read `σ̂²=n⁻¹Σ(x_i-x̄)²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

### Audit 125

Re-read `I_μ=n/σ²` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
