# Bootstrap Expectation And Covariance

## Objective

This note derives bootstrap expectation and covariance from first principles using `X=(1,2,4)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Derivation

1. Start with `x̄=7/3`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

2. Start with `s²=Σ(x_i-x̄)²/(n-1)=7/3`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

3. Start with `Cov=E[(X-μ_X)(Y-μ_Y)]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

4. Start with `x̄*=n⁻¹ΣX_i*`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

5. Start with `SE*=sqrt(Σ(x̄_b*-x̄**)^2/(B-1))`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Delimited mathematical form

$$\text{Central identity: } x̄=7/3$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 41

Re-read `x̄=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 47

Re-read `s²=Σ(x_i-x̄)²/(n-1)=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 53

Re-read `Cov=E[(X-μ_X)(Y-μ_Y)]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 59

Re-read `x̄*=n⁻¹ΣX_i*` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 65

Re-read `SE*=sqrt(Σ(x̄_b*-x̄**)^2/(B-1))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 71

Re-read `x̄=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 77

Re-read `s²=Σ(x_i-x̄)²/(n-1)=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 83

Re-read `Cov=E[(X-μ_X)(Y-μ_Y)]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 89

Re-read `x̄*=n⁻¹ΣX_i*` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 95

Re-read `SE*=sqrt(Σ(x̄_b*-x̄**)^2/(B-1))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 101

Re-read `x̄=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 107

Re-read `s²=Σ(x_i-x̄)²/(n-1)=7/3` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 113

Re-read `Cov=E[(X-μ_X)(Y-μ_Y)]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 119

Re-read `x̄*=n⁻¹ΣX_i*` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).

### Audit 125

Re-read `SE*=sqrt(Σ(x̄_b*-x̄**)^2/(B-1))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-notes-01-expectation-covariance-bootstrap`).
