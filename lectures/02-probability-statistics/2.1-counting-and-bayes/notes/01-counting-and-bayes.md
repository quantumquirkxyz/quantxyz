# Bayes Theorem

## Objective

This note derives Bayes theorem from first principles using `P(A)=.02, P(+|A)=.90, P(+|Aᶜ)=.10`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Derivation

1. Start with `P(+)=.02(.90)+.98(.10)=.116`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

2. Start with `P(A|+)=P(+|A)P(A)/P(+)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

3. Start with `P(A|+)=.018/.116=.15517`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

4. Start with `posterior odds=prior odds×likelihood ratio`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

5. Start with `posterior odds=.15517/.84483=.1837`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Delimited mathematical form

$$\text{Central identity: } P(+)=.02(.90)+.98(.10)=.116$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 41

Re-read `P(+)=.02(.90)+.98(.10)=.116` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 47

Re-read `P(A|+)=P(+|A)P(A)/P(+)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 53

Re-read `P(A|+)=.018/.116=.15517` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 59

Re-read `posterior odds=prior odds×likelihood ratio` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 65

Re-read `posterior odds=.15517/.84483=.1837` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 71

Re-read `P(+)=.02(.90)+.98(.10)=.116` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 77

Re-read `P(A|+)=P(+|A)P(A)/P(+)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 83

Re-read `P(A|+)=.018/.116=.15517` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 89

Re-read `posterior odds=prior odds×likelihood ratio` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 95

Re-read `posterior odds=.15517/.84483=.1837` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 101

Re-read `P(+)=.02(.90)+.98(.10)=.116` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 107

Re-read `P(A|+)=P(+|A)P(A)/P(+)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 113

Re-read `P(A|+)=.018/.116=.15517` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 119

Re-read `posterior odds=prior odds×likelihood ratio` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).

### Audit 125

Re-read `posterior odds=.15517/.84483=.1837` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.1-counting-and-bayes-notes-01-counting-and-bayes`).
