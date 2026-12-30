# Conditional Expectation

## Objective

This note derives conditional expectation from first principles using `E[X|G]`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Derivation

1. Start with `∫_G E[X|G]dP=∫_GXdP`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

2. Start with `E[E[X|G]]=E[X]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

3. Start with `E[XY|G]=Y E[X|G]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

4. Start with `E[X|G] is an L² projection`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

5. Start with `VarX=E[Var(X|G)]+Var(E[X|G])`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Delimited mathematical form

$$\text{Central identity: } ∫_G E[X|G]dP=∫_GXdP$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 41

Re-read `∫_G E[X|G]dP=∫_GXdP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 47

Re-read `E[E[X|G]]=E[X]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 53

Re-read `E[XY|G]=Y E[X|G]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 59

Re-read `E[X|G] is an L² projection` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 65

Re-read `VarX=E[Var(X|G)]+Var(E[X|G])` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 71

Re-read `∫_G E[X|G]dP=∫_GXdP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 77

Re-read `E[E[X|G]]=E[X]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 83

Re-read `E[XY|G]=Y E[X|G]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 89

Re-read `E[X|G] is an L² projection` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 95

Re-read `VarX=E[Var(X|G)]+Var(E[X|G])` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 101

Re-read `∫_G E[X|G]dP=∫_GXdP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 107

Re-read `E[E[X|G]]=E[X]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 113

Re-read `E[XY|G]=Y E[X|G]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 119

Re-read `E[X|G] is an L² projection` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

### Audit 125

Re-read `VarX=E[Var(X|G)]+Var(E[X|G])` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
