# Bayes, Kl, And Kelly

## Objective

This note derives Bayes, KL, and Kelly from first principles using `Bernoulli p with odds b`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Derivation

1. Start with `posterior∝likelihood×prior`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

2. Start with `D_KL(P||Q)=Σp_i log(p_i/q_i)≥0`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

3. Start with `g(f)=p log(1+bf)+(1-p)log(1-f)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

4. Start with `g'(f)=pb/(1+bf)-(1-p)/(1-f)`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

5. Start with `f*=((1+b)p-1)/b`.
   Identify the input, operation, and target quantity.
   Preserve the intermediate expression before simplifying.
   Check the boundary condition, normalization, or sample convention required by this step (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Delimited mathematical form

$$\text{Central identity: } posterior∝likelihood×prior$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 41

Re-read `posterior∝likelihood×prior` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 47

Re-read `D_KL(P||Q)=Σp_i log(p_i/q_i)≥0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 53

Re-read `g(f)=p log(1+bf)+(1-p)log(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 59

Re-read `g'(f)=pb/(1+bf)-(1-p)/(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 65

Re-read `f*=((1+b)p-1)/b` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 71

Re-read `posterior∝likelihood×prior` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 77

Re-read `D_KL(P||Q)=Σp_i log(p_i/q_i)≥0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 83

Re-read `g(f)=p log(1+bf)+(1-p)log(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 89

Re-read `g'(f)=pb/(1+bf)-(1-p)/(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 95

Re-read `f*=((1+b)p-1)/b` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 101

Re-read `posterior∝likelihood×prior` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 107

Re-read `D_KL(P||Q)=Σp_i log(p_i/q_i)≥0` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 113

Re-read `g(f)=p log(1+bf)+(1-p)log(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 119

Re-read `g'(f)=pb/(1+bf)-(1-p)/(1-f)` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Verify legality under the assumptions and exclude future information (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
Compare the symbolic form with a hand calculation and the companion problem (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).

### Audit 125

Re-read `f*=((1+b)p-1)/b` and name its input, operation, output, and unit (lesson `lectures-02-probability-statistics-2.11-bayesian-kl-and-kelly-notes-01-bayesian-kl-and-kelly`).
