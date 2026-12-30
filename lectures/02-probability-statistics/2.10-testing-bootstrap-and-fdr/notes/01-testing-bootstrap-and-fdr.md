# Testing And Bootstrap

## Objective

This note derives testing and bootstrap from first principles using `H₀:μ=0`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Derivation

1. Start with `t=x̄/(s/sqrt(n))`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

2. Start with `Gaussian H₀ gives Student t`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

3. Start with `bootstrap resamples rows with replacement`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

4. Start with `p*=P*(T*≥T_obs)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

5. Start with `BH rejects p_(i)≤iq/m`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Delimited mathematical form

$$\text{Central identity: } t=x̄/(s/sqrt(n))$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 41

Re-read `t=x̄/(s/sqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 47

Re-read `Gaussian H₀ gives Student t` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 53

Re-read `bootstrap resamples rows with replacement` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 59

Re-read `p*=P*(T*≥T_obs)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 65

Re-read `BH rejects p_(i)≤iq/m` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 71

Re-read `t=x̄/(s/sqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 77

Re-read `Gaussian H₀ gives Student t` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 83

Re-read `bootstrap resamples rows with replacement` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 89

Re-read `p*=P*(T*≥T_obs)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 95

Re-read `BH rejects p_(i)≤iq/m` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 101

Re-read `t=x̄/(s/sqrt(n))` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 107

Re-read `Gaussian H₀ gives Student t` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 113

Re-read `bootstrap resamples rows with replacement` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 119

Re-read `p*=P*(T*≥T_obs)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

### Audit 125

Re-read `BH rejects p_(i)≤iq/m` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
