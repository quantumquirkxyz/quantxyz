# Linear Systems

## Objective

This note derives linear systems from first principles using `A=[[2,1],[1,3]], b=(1,2)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Derivation

1. Start with `det(A)=5`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

2. Start with `A⁻¹=1/5[[3,-1],[-1,2]]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

3. Start with `x=A⁻¹b=(1/5,3/5)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

4. Start with `κ₂(A)=||A||₂||A⁻¹||₂`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

5. Start with `δx≈A⁻¹(δb-δAx)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Delimited mathematical form

$$\text{Central identity: } det(A)=5$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 41

Re-read `det(A)=5` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 47

Re-read `A⁻¹=1/5[[3,-1],[-1,2]]` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 53

Re-read `x=A⁻¹b=(1/5,3/5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 59

Re-read `κ₂(A)=||A||₂||A⁻¹||₂` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 65

Re-read `δx≈A⁻¹(δb-δAx)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 71

Re-read `det(A)=5` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 77

Re-read `A⁻¹=1/5[[3,-1],[-1,2]]` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 83

Re-read `x=A⁻¹b=(1/5,3/5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 89

Re-read `κ₂(A)=||A||₂||A⁻¹||₂` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 95

Re-read `δx≈A⁻¹(δb-δAx)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 101

Re-read `det(A)=5` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 107

Re-read `A⁻¹=1/5[[3,-1],[-1,2]]` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 113

Re-read `x=A⁻¹b=(1/5,3/5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 119

Re-read `κ₂(A)=||A||₂||A⁻¹||₂` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

### Audit 125

Re-read `δx≈A⁻¹(δb-δAx)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
