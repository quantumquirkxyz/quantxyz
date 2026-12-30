# Eigenvalues, Svd, And Pca

## Objective

This note derives eigenvalues, SVD, and PCA from first principles using `X=diag(2,1)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Derivation

1. Start with `XᵀX=diag(4,1)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

2. Start with `σ₁=2, σ₂=1`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

3. Start with `v₁=(1,0), v₂=(0,1)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

4. Start with `λ₁=4/3 for XᵀX/3`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

5. Start with `X₁=σ₁u₁v₁ᵀ`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Delimited mathematical form

$$\text{Central identity: } XᵀX=diag(4,1)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 41

Re-read `XᵀX=diag(4,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 47

Re-read `σ₁=2, σ₂=1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 53

Re-read `v₁=(1,0), v₂=(0,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 59

Re-read `λ₁=4/3 for XᵀX/3` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 65

Re-read `X₁=σ₁u₁v₁ᵀ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 71

Re-read `XᵀX=diag(4,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 77

Re-read `σ₁=2, σ₂=1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 83

Re-read `v₁=(1,0), v₂=(0,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 89

Re-read `λ₁=4/3 for XᵀX/3` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 95

Re-read `X₁=σ₁u₁v₁ᵀ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 101

Re-read `XᵀX=diag(4,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 107

Re-read `σ₁=2, σ₂=1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 113

Re-read `v₁=(1,0), v₂=(0,1)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 119

Re-read `λ₁=4/3 for XᵀX/3` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

### Audit 125

Re-read `X₁=σ₁u₁v₁ᵀ` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
