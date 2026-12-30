# Mgfs And Clt

## Objective

This note derives MGFs and CLT from first principles using `X_i iid with mean μ and variance σ²`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Derivation

1. Start with `M_X(t)=E[e^{tX}]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

2. Start with `M'_X(0)=μ and M''_X(0)=E[X²]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

3. Start with `M_{ΣX_i}(t)=M_X(t)^n`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

4. Start with `Z_n=(ΣX_i-nμ)/(σsqrt(n))`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

5. Start with `Z_n⇒N(0,1)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Delimited mathematical form

$$\text{Central identity: } M_X(t)=E[e^{tX}]$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 41

Re-read `M_X(t)=E[e^{tX}]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 47

Re-read `M'_X(0)=μ and M''_X(0)=E[X²]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 53

Re-read `M_{ΣX_i}(t)=M_X(t)^n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 59

Re-read `Z_n=(ΣX_i-nμ)/(σsqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 65

Re-read `Z_n⇒N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 71

Re-read `M_X(t)=E[e^{tX}]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 77

Re-read `M'_X(0)=μ and M''_X(0)=E[X²]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 83

Re-read `M_{ΣX_i}(t)=M_X(t)^n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 89

Re-read `Z_n=(ΣX_i-nμ)/(σsqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 95

Re-read `Z_n⇒N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 101

Re-read `M_X(t)=E[e^{tX}]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 107

Re-read `M'_X(0)=μ and M''_X(0)=E[X²]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 113

Re-read `M_{ΣX_i}(t)=M_X(t)^n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 119

Re-read `Z_n=(ΣX_i-nμ)/(σsqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).

### Audit 125

Re-read `Z_n⇒N(0,1)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.5-mgf-cf-and-clt-notes-01-mgf-cf-and-clt`).
