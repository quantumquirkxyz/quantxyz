# Linear Odes

## Objective

This note derives linear ODEs from first principles using `x'(t)=-κx(t), x(0)=x₀`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Derivation

1. Start with `x(t)=x₀exp(-κt)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

2. Start with `x(t+Δ)=exp(-κΔ)x(t)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

3. Start with `τ=1/κ`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

4. Start with `d(x²)/dt=-2κx²`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

5. Start with `Euler: x_{n+1}=(1-κΔt)x_n`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Delimited mathematical form

$$\text{Central identity: } x(t)=x₀exp(-κt)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 41

Re-read `x(t)=x₀exp(-κt)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 47

Re-read `x(t+Δ)=exp(-κΔ)x(t)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 53

Re-read `τ=1/κ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 59

Re-read `d(x²)/dt=-2κx²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 65

Re-read `Euler: x_{n+1}=(1-κΔt)x_n` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 71

Re-read `x(t)=x₀exp(-κt)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 77

Re-read `x(t+Δ)=exp(-κΔ)x(t)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 83

Re-read `τ=1/κ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 89

Re-read `d(x²)/dt=-2κx²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 95

Re-read `Euler: x_{n+1}=(1-κΔt)x_n` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 101

Re-read `x(t)=x₀exp(-κt)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 107

Re-read `x(t+Δ)=exp(-κΔ)x(t)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 113

Re-read `τ=1/κ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 119

Re-read `d(x²)/dt=-2κx²` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

### Audit 125

Re-read `Euler: x_{n+1}=(1-κΔt)x_n` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
