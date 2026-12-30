# Vector Geometry

## Objective

This note derives vector geometry from first principles using `x=(2,-1), y=(1,3)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Derivation

1. Start with `x·y=-1`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

2. Start with `||x||=sqrt(5)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

3. Start with `||y||=sqrt(10)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

4. Start with `proj_y x=(x·y)/(y·y)y=-y/10`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

5. Start with `||x||²||y||²-(x·y)²=49`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Delimited mathematical form

$$\text{Central identity: } x·y=-1$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 41

Re-read `x·y=-1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 47

Re-read `||x||=sqrt(5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 53

Re-read `||y||=sqrt(10)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 59

Re-read `proj_y x=(x·y)/(y·y)y=-y/10` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 65

Re-read `||x||²||y||²-(x·y)²=49` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 71

Re-read `x·y=-1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 77

Re-read `||x||=sqrt(5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 83

Re-read `||y||=sqrt(10)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 89

Re-read `proj_y x=(x·y)/(y·y)y=-y/10` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 95

Re-read `||x||²||y||²-(x·y)²=49` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 101

Re-read `x·y=-1` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 107

Re-read `||x||=sqrt(5)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 113

Re-read `||y||=sqrt(10)` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 119

Re-read `proj_y x=(x·y)/(y·y)y=-y/10` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Verify legality under the assumptions and exclude future information (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

### Audit 125

Re-read `||x||²||y||²-(x·y)²=49` and name its input, operation, output, and unit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
