# Gaussian Integration

## Objective

This note derives Gaussian integration from first principles using `I(a)=∫exp(-a x²)dx`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Derivation

1. Start with `I(a)^2=∫∫exp(-a(x²+y²))dxdy`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

2. Start with `x=r cosθ, y=r sinθ`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

3. Start with `I(a)^2=2π∫_0^∞r exp(-ar²)dr`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

4. Start with `I(a)=sqrt(π/a)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

5. Start with `∫_0^∞x exp(-ax²)dx=1/(2a)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Delimited mathematical form

$$\text{Central identity: } I(a)^2=∫∫exp(-a(x²+y²))dxdy$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 41

Re-read `I(a)^2=∫∫exp(-a(x²+y²))dxdy` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 47

Re-read `x=r cosθ, y=r sinθ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 53

Re-read `I(a)^2=2π∫_0^∞r exp(-ar²)dr` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 59

Re-read `I(a)=sqrt(π/a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 65

Re-read `∫_0^∞x exp(-ax²)dx=1/(2a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 71

Re-read `I(a)^2=∫∫exp(-a(x²+y²))dxdy` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 77

Re-read `x=r cosθ, y=r sinθ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 83

Re-read `I(a)^2=2π∫_0^∞r exp(-ar²)dr` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 89

Re-read `I(a)=sqrt(π/a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 95

Re-read `∫_0^∞x exp(-ax²)dx=1/(2a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 101

Re-read `I(a)^2=∫∫exp(-a(x²+y²))dxdy` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 107

Re-read `x=r cosθ, y=r sinθ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 113

Re-read `I(a)^2=2π∫_0^∞r exp(-ar²)dr` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 119

Re-read `I(a)=sqrt(π/a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).

### Audit 125

Re-read `∫_0^∞x exp(-ax²)dx=1/(2a)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.2-integration-and-gaussian-integrals-notes-01-integration-and-gaussian-integrals`).
