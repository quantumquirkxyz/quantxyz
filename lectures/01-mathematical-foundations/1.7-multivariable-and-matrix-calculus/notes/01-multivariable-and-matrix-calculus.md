# Multivariable Calculus

## Objective

This note derives multivariable calculus from first principles using `g(x,y)=x²y+sin(xy)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Derivation

1. Start with `∂ₓg=2xy+y cos(xy)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

2. Start with `∂ᵧg=x²+x cos(xy)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

3. Start with `dg=∇g·d(x,y)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

4. Start with `H_{11}=2y-y²sin(xy)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

5. Start with `d(A⁻¹)=-A⁻¹(dA)A⁻¹`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Delimited mathematical form

$$\text{Central identity: } ∂ₓg=2xy+y cos(xy)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 41

Re-read `∂ₓg=2xy+y cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 47

Re-read `∂ᵧg=x²+x cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 53

Re-read `dg=∇g·d(x,y)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 59

Re-read `H_{11}=2y-y²sin(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 65

Re-read `d(A⁻¹)=-A⁻¹(dA)A⁻¹` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 71

Re-read `∂ₓg=2xy+y cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 77

Re-read `∂ᵧg=x²+x cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 83

Re-read `dg=∇g·d(x,y)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 89

Re-read `H_{11}=2y-y²sin(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 95

Re-read `d(A⁻¹)=-A⁻¹(dA)A⁻¹` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 101

Re-read `∂ₓg=2xy+y cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 107

Re-read `∂ᵧg=x²+x cos(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 113

Re-read `dg=∇g·d(x,y)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 119

Re-read `H_{11}=2y-y²sin(xy)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

### Audit 125

Re-read `d(A⁻¹)=-A⁻¹(dA)A⁻¹` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
