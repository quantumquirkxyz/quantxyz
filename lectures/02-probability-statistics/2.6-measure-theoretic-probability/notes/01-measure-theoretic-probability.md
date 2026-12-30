# Measure-Theoretic Probability

## Objective

This note derives measure-theoretic probability from first principles using `(Ω,F,P), P(Ω)=1`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Derivation

1. Start with `P(∅)=0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

2. Start with `P(∪A_n)=ΣP(A_n) for disjoint A_n`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

3. Start with `E[X]=∫_ΩX dP`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

4. Start with `P(X>x)=∫1_{X>x}dP`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

5. Start with `E[X]=∫₀∞P(X>t)dt-∫₀∞P(X<-t)dt`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Delimited mathematical form

$$\text{Central identity: } P(∅)=0$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 41

Re-read `P(∅)=0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 47

Re-read `P(∪A_n)=ΣP(A_n) for disjoint A_n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 53

Re-read `E[X]=∫_ΩX dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 59

Re-read `P(X>x)=∫1_{X>x}dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 65

Re-read `E[X]=∫₀∞P(X>t)dt-∫₀∞P(X<-t)dt` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 71

Re-read `P(∅)=0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 77

Re-read `P(∪A_n)=ΣP(A_n) for disjoint A_n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 83

Re-read `E[X]=∫_ΩX dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 89

Re-read `P(X>x)=∫1_{X>x}dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 95

Re-read `E[X]=∫₀∞P(X>t)dt-∫₀∞P(X<-t)dt` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 101

Re-read `P(∅)=0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 107

Re-read `P(∪A_n)=ΣP(A_n) for disjoint A_n` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 113

Re-read `E[X]=∫_ΩX dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 119

Re-read `P(X>x)=∫1_{X>x}dP` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).

### Audit 125

Re-read `E[X]=∫₀∞P(X>t)dt-∫₀∞P(X<-t)dt` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.6-measure-theoretic-probability-notes-01-measure-theoretic-probability`).
