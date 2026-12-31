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

1. Start with \(E[X^p]<∞ iff p<α\).

2. Start with \(max(X_i)/n^{1/α} has stable scaling\).

3. Start with \(u=F_X(x), v=F_Y(y) are uniform\).

4. Start with \(F_{XY}=C(F_X,F_Y)\).

5. Start with \(α̂⁻¹=k⁻¹Σ_{i=1}^k(logX_{n-i+1}-logX_{n-k})\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.8-heavy-tails-evt-and-copulas-notes-01-heavy-tails-evt-and-copulas`).

## Delimited mathematical form

$\text{Central identity: } E[X^p]<∞ iff p<α$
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

## Additional worked checks for Heavy Tails And Copulas

For heavy tails and copulas, calculate the output with the reference input and write the unit beside the result.
For heavy tails and copulas, repeat the calculation after increasing the first input by one percent.
For heavy tails and copulas, compare the absolute response with the response measured in relative units.
For heavy tails and copulas, identify the parameter that controls scale and the parameter that controls direction.
For heavy tails and copulas, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For heavy tails and copulas, verify that the data timestamp precedes the decision timestamp.
For heavy tails and copulas, test a zero-exposure case and record the expected limiting value.
For heavy tails and copulas, test a negative or invalid input and require an explicit failure.
For heavy tails and copulas, inspect whether rounding changes the sign of the final quantity.
For heavy tails and copulas, preserve the unrounded intermediate value in the notebook output.
For heavy tails and copulas, compare the implementation with a second independently written calculation.
For heavy tails and copulas, report the tolerance before comparing floating-point values.
For heavy tails and copulas, record the random seed only when a random draw is actually used.
For heavy tails and copulas, document the sample frequency and timezone in the experiment metadata.
For heavy tails and copulas, distinguish a model assumption from a fact observed in data.
For heavy tails and copulas, explain which failure mode would make the formula economically misleading.
For heavy tails and copulas, add a sensitivity row for a small positive perturbation.
For heavy tails and copulas, add a sensitivity row for a small negative perturbation.
For heavy tails and copulas, verify that units remain consistent after annualization or rescaling.
For heavy tails and copulas, state whether dependence between observations changes the uncertainty calculation.
For heavy tails and copulas, identify a possible look-ahead path and the timestamp check that blocks it.
For heavy tails and copulas, identify a possible survivorship path and the universe check that blocks it.
For heavy tails and copulas, state what synthetic data can test and what it cannot establish.
For heavy tails and copulas, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For heavy tails and copulas, write one unit test for a known analytical value.
For heavy tails and copulas, write one invariant test for a boundary or conservation relationship.
For heavy tails and copulas, write one negative test for malformed input.
For heavy tails and copulas, store the configuration hash beside the output artifact.
For heavy tails and copulas, reproduce the calculation from a clean checkout before interpreting it.
For heavy tails and copulas, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Heavy Tails And Copulas

1. For heavy tails and copulas, define the target before looking at any computed output.
2. For heavy tails and copulas, write the input vector and preserve its ordering.
3. For heavy tails and copulas, record whether each quantity is a level, return, rate, price, or probability.
4. For heavy tails and copulas, state the time unit and the endpoint convention.
5. For heavy tails and copulas, separate deterministic arithmetic from random sampling.
6. For heavy tails and copulas, use a reference value that can be computed by hand.
7. For heavy tails and copulas, calculate the numerator before calculating the denominator.
8. For heavy tails and copulas, check the denominator is finite and non-zero.
9. For heavy tails and copulas, retain sufficient precision for the final comparison.
10. For heavy tails and copulas, compare the sign with the economic interpretation.
11. For heavy tails and copulas, check the magnitude against a boundary case.
12. For heavy tails and copulas, perturb the first input and record the directional response.
13. For heavy tails and copulas, perturb the second input and record the directional response.
14. For heavy tails and copulas, repeat the calculation with a different representation of the same input.
15. For heavy tails and copulas, report the absolute difference from the reference calculation.
16. For heavy tails and copulas, report the relative difference when the reference is non-zero.
17. For heavy tails and copulas, set the declared tolerance before running the assertion.
18. For heavy tails and copulas, reject non-finite values instead of converting them to zero.
19. For heavy tails and copulas, reject missing timestamps instead of inferring them from row order.
20. For heavy tails and copulas, reject a future information field at the decision boundary.
21. For heavy tails and copulas, keep synthetic examples separate from market evidence.
22. For heavy tails and copulas, preserve the configuration used to obtain the displayed number.
23. For heavy tails and copulas, record the source path of the implementation under test.
24. For heavy tails and copulas, add a negative test for an invalid unit or scale.
25. For heavy tails and copulas, add a boundary test for zero exposure or zero horizon.
26. For heavy tails and copulas, add an invariant test for the mathematical relationship.
27. For heavy tails and copulas, compare a library result with an independent reference.
28. For heavy tails and copulas, explain which assumption controls uncertainty.
29. For heavy tails and copulas, explain which assumption controls economic interpretation.
30. For heavy tails and copulas, identify one condition that would falsify the model.
31. For heavy tails and copulas, state whether the conclusion is conditional or empirical.
32. For heavy tails and copulas, state whether the result is local, asymptotic, or global.
33. For heavy tails and copulas, check whether rescaling changes the reported units.
34. For heavy tails and copulas, check whether annualization uses the declared sampling frequency.
35. For heavy tails and copulas, check whether the sample selection could introduce survivorship.
36. For heavy tails and copulas, check whether the evaluation could leak future labels.
37. For heavy tails and copulas, save the output artifact with a deterministic identifier.
38. For heavy tails and copulas, re-run the calculation from a clean environment.
39. For heavy tails and copulas, compare the clean result with the local result.
40. For heavy tails and copulas, preserve a failure report when a gate rejects the input.
41. For heavy tails and copulas, do not replace a failed assumption with a convenient default.
42. For heavy tails and copulas, use the result to answer the stated question and no broader question.
43. For heavy tails and copulas, write the next competence exercise as a measurable calculation.
