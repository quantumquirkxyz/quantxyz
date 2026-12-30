# Portfolio Quadratic Forms

## Objective

This note derives portfolio quadratic forms from first principles using `Σ=[[.04,.01],[.01,.09]], w=(.6,.4)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Derivation

1. Start with `Σw=(.028,.042)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

2. Start with `wᵀΣw=.0336`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

3. Start with `σ_p=sqrt(.0336)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

4. Start with `∇_w(wᵀΣw)=2Σw`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

5. Start with `det(Σ)=.0035>0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Delimited mathematical form

$$\text{Central identity: } Σw=(.028,.042)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 41

Re-read `Σw=(.028,.042)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 47

Re-read `wᵀΣw=.0336` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 53

Re-read `σ_p=sqrt(.0336)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 59

Re-read `∇_w(wᵀΣw)=2Σw` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 65

Re-read `det(Σ)=.0035>0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 71

Re-read `Σw=(.028,.042)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 77

Re-read `wᵀΣw=.0336` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 83

Re-read `σ_p=sqrt(.0336)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 89

Re-read `∇_w(wᵀΣw)=2Σw` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 95

Re-read `det(Σ)=.0035>0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 101

Re-read `Σw=(.028,.042)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 107

Re-read `wᵀΣw=.0336` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 113

Re-read `σ_p=sqrt(.0336)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 119

Re-read `∇_w(wᵀΣw)=2Σw` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

### Audit 125

Re-read `det(Σ)=.0035>0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
