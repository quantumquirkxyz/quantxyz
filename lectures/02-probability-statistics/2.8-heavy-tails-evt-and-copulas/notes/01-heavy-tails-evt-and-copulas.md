# Heavy Tails And Copulas

## Objective

This note derives heavy tails and copulas from first principles using `P(X>x)≈Cx^{-α}`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Derivation

1. Start with `E[X^p]<∞ iff p<α`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

2. Start with `max(X_i)/n^{1/α} has stable scaling`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

3. Start with `u=F_X(x), v=F_Y(y) are uniform`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

4. Start with `F_{XY}=C(F_X,F_Y)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

5. Start with `α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Delimited mathematical form

$$\text{Central identity: } E[X^p]<∞ iff p<α$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 41

Re-read `E[X^p]<∞ iff p<α` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 47

Re-read `max(X_i)/n^{1/α} has stable scaling` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 53

Re-read `u=F_X(x), v=F_Y(y) are uniform` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 59

Re-read `F_{XY}=C(F_X,F_Y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 65

Re-read `α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 71

Re-read `E[X^p]<∞ iff p<α` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 77

Re-read `max(X_i)/n^{1/α} has stable scaling` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 83

Re-read `u=F_X(x), v=F_Y(y) are uniform` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 89

Re-read `F_{XY}=C(F_X,F_Y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 95

Re-read `α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 101

Re-read `E[X^p]<∞ iff p<α` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 107

Re-read `max(X_i)/n^{1/α} has stable scaling` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 113

Re-read `u=F_X(x), v=F_Y(y) are uniform` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 119

Re-read `F_{XY}=C(F_X,F_Y)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

### Audit 125

Re-read `α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
