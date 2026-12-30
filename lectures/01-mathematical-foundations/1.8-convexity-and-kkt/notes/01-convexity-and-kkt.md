# Convexity And Kkt

## Objective

This note derives convexity and KKT from first principles using `min (x-2)² subject to x≥1`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Derivation

1. Start with `L=(x-2)²+λ(1-x)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

2. Start with `∂ₓL=2(x-2)-λ=0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

3. Start with `λ≥0 and x-1≥0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

4. Start with `λ(x-1)=0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

5. Start with `x*=2, λ*=0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Delimited mathematical form

$$\text{Central identity: } L=(x-2)²+λ(1-x)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 41

Re-read `L=(x-2)²+λ(1-x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 47

Re-read `∂ₓL=2(x-2)-λ=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 53

Re-read `λ≥0 and x-1≥0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 59

Re-read `λ(x-1)=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 65

Re-read `x*=2, λ*=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 71

Re-read `L=(x-2)²+λ(1-x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 77

Re-read `∂ₓL=2(x-2)-λ=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 83

Re-read `λ≥0 and x-1≥0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 89

Re-read `λ(x-1)=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 95

Re-read `x*=2, λ*=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 101

Re-read `L=(x-2)²+λ(1-x)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 107

Re-read `∂ₓL=2(x-2)-λ=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 113

Re-read `λ≥0 and x-1≥0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 119

Re-read `λ(x-1)=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

### Audit 125

Re-read `x*=2, λ*=0` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
