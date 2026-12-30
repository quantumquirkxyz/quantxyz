# Sequence Limits

## Objective

This note derives sequence limits from first principles using `a_n=(1+1/n)^n`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Derivation

1. Start with `log a_n=n log(1+1/n)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

2. Start with `log(1+u)=u-u²/2+O(u³)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

3. Start with `log a_n=1-1/(2n)+O(n⁻²)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

4. Start with `a_n→e`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

5. Start with `|a_n-e|=O(n⁻¹)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Delimited mathematical form

$$\text{Central identity: } log a_n=n log(1+1/n)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 41

Re-read `log a_n=n log(1+1/n)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 47

Re-read `log(1+u)=u-u²/2+O(u³)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 53

Re-read `log a_n=1-1/(2n)+O(n⁻²)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 59

Re-read `a_n→e` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 65

Re-read `|a_n-e|=O(n⁻¹)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 71

Re-read `log a_n=n log(1+1/n)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 77

Re-read `log(1+u)=u-u²/2+O(u³)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 83

Re-read `log a_n=1-1/(2n)+O(n⁻²)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 89

Re-read `a_n→e` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 95

Re-read `|a_n-e|=O(n⁻¹)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 101

Re-read `log a_n=n log(1+1/n)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 107

Re-read `log(1+u)=u-u²/2+O(u³)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 113

Re-read `log a_n=1-1/(2n)+O(n⁻²)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 119

Re-read `a_n→e` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

### Audit 125

Re-read `|a_n-e|=O(n⁻¹)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
