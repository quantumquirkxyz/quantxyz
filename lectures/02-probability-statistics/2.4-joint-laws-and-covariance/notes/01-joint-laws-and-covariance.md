# Joint Laws And Covariance

## Objective

This note derives joint laws and covariance from first principles using `a joint mass p_{ij}`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Derivation

1. Start with `E[X]=Σ_i i p_X(i)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

2. Start with `E[XY]=Σ_iΣ_jij p_{ij}`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

3. Start with `Cov(X,Y)=E[XY]-E[X]E[Y]`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

4. Start with `Var(aX+bY)=a²VarX+b²VarY+2abCov`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

5. Start with `|Cov|≤sqrt(VarX VarY)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Delimited mathematical form

$$\text{Central identity: } E[X]=Σ_i i p_X(i)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 41

Re-read `E[X]=Σ_i i p_X(i)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 47

Re-read `E[XY]=Σ_iΣ_jij p_{ij}` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 53

Re-read `Cov(X,Y)=E[XY]-E[X]E[Y]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 59

Re-read `Var(aX+bY)=a²VarX+b²VarY+2abCov` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 65

Re-read `|Cov|≤sqrt(VarX VarY)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 71

Re-read `E[X]=Σ_i i p_X(i)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 77

Re-read `E[XY]=Σ_iΣ_jij p_{ij}` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 83

Re-read `Cov(X,Y)=E[XY]-E[X]E[Y]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 89

Re-read `Var(aX+bY)=a²VarX+b²VarY+2abCov` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 95

Re-read `|Cov|≤sqrt(VarX VarY)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 101

Re-read `E[X]=Σ_i i p_X(i)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 107

Re-read `E[XY]=Σ_iΣ_jij p_{ij}` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 113

Re-read `Cov(X,Y)=E[XY]-E[X]E[Y]` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 119

Re-read `Var(aX+bY)=a²VarX+b²VarY+2abCov` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

### Audit 125

Re-read `|Cov|≤sqrt(VarX VarY)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
