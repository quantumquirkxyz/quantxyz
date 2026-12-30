# Taylor Approximation

## Objective

This note derives Taylor approximation from first principles using `f(x)=log(1+x)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Derivation

1. Start with `f'(x)=1/(1+x)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

2. Start with `f''(x)=-1/(1+x)²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

3. Start with `f'''(x)=2/(1+x)³`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

4. Start with `T₂(x)=x-x²/2`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

5. Start with `R₂(x)=f'''(ξ)x³/6`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Delimited mathematical form

$$\text{Central identity: } f'(x)=1/(1+x)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 41

Re-read `f'(x)=1/(1+x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 47

Re-read `f''(x)=-1/(1+x)²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 53

Re-read `f'''(x)=2/(1+x)³` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 59

Re-read `T₂(x)=x-x²/2` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 65

Re-read `R₂(x)=f'''(ξ)x³/6` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 71

Re-read `f'(x)=1/(1+x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 77

Re-read `f''(x)=-1/(1+x)²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 83

Re-read `f'''(x)=2/(1+x)³` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 89

Re-read `T₂(x)=x-x²/2` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 95

Re-read `R₂(x)=f'''(ξ)x³/6` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 101

Re-read `f'(x)=1/(1+x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 107

Re-read `f''(x)=-1/(1+x)²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 113

Re-read `f'''(x)=2/(1+x)³` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 119

Re-read `T₂(x)=x-x²/2` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

### Audit 125

Re-read `R₂(x)=f'''(ξ)x³/6` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
