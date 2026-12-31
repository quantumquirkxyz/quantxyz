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

1. Start with \(∫_G E[X|G]dP=∫_GXdP\).

2. Start with \(E[E[X|G]]=E[X]\).

3. Start with \(E[XY|G]=Y E[X|G]\).

4. Start with \(E[X|G] is an L² projection\).

5. Start with \(VarX=E[Var(X|G)]+Var(E[X|G])\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.7-conditional-expectation-notes-01-conditional-expectation`).

## Delimited mathematical form

$\text{Central identity: } ∫_G E[X|G]dP=∫_GXdP$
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

## Additional worked checks for Conditional Expectation

For conditional expectation, calculate the output with the reference input and write the unit beside the result.
For conditional expectation, repeat the calculation after increasing the first input by one percent.
For conditional expectation, compare the absolute response with the response measured in relative units.
For conditional expectation, identify the parameter that controls scale and the parameter that controls direction.
For conditional expectation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For conditional expectation, verify that the data timestamp precedes the decision timestamp.
For conditional expectation, test a zero-exposure case and record the expected limiting value.
For conditional expectation, test a negative or invalid input and require an explicit failure.
For conditional expectation, inspect whether rounding changes the sign of the final quantity.
For conditional expectation, preserve the unrounded intermediate value in the notebook output.
For conditional expectation, compare the implementation with a second independently written calculation.
For conditional expectation, report the tolerance before comparing floating-point values.
For conditional expectation, record the random seed only when a random draw is actually used.
For conditional expectation, document the sample frequency and timezone in the experiment metadata.
For conditional expectation, distinguish a model assumption from a fact observed in data.
For conditional expectation, explain which failure mode would make the formula economically misleading.
For conditional expectation, add a sensitivity row for a small positive perturbation.
For conditional expectation, add a sensitivity row for a small negative perturbation.
For conditional expectation, verify that units remain consistent after annualization or rescaling.
For conditional expectation, state whether dependence between observations changes the uncertainty calculation.
For conditional expectation, identify a possible look-ahead path and the timestamp check that blocks it.
For conditional expectation, identify a possible survivorship path and the universe check that blocks it.
For conditional expectation, state what synthetic data can test and what it cannot establish.
For conditional expectation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For conditional expectation, write one unit test for a known analytical value.
For conditional expectation, write one invariant test for a boundary or conservation relationship.
For conditional expectation, write one negative test for malformed input.
For conditional expectation, store the configuration hash beside the output artifact.
For conditional expectation, reproduce the calculation from a clean checkout before interpreting it.
For conditional expectation, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Conditional Expectation

1. For conditional expectation, define the target before looking at any computed output.
2. For conditional expectation, write the input vector and preserve its ordering.
3. For conditional expectation, record whether each quantity is a level, return, rate, price, or probability.
4. For conditional expectation, state the time unit and the endpoint convention.
5. For conditional expectation, separate deterministic arithmetic from random sampling.
6. For conditional expectation, use a reference value that can be computed by hand.
7. For conditional expectation, calculate the numerator before calculating the denominator.
8. For conditional expectation, check the denominator is finite and non-zero.
9. For conditional expectation, retain sufficient precision for the final comparison.
10. For conditional expectation, compare the sign with the economic interpretation.
11. For conditional expectation, check the magnitude against a boundary case.
12. For conditional expectation, perturb the first input and record the directional response.
13. For conditional expectation, perturb the second input and record the directional response.
14. For conditional expectation, repeat the calculation with a different representation of the same input.
15. For conditional expectation, report the absolute difference from the reference calculation.
16. For conditional expectation, report the relative difference when the reference is non-zero.
17. For conditional expectation, set the declared tolerance before running the assertion.
18. For conditional expectation, reject non-finite values instead of converting them to zero.
19. For conditional expectation, reject missing timestamps instead of inferring them from row order.
20. For conditional expectation, reject a future information field at the decision boundary.
21. For conditional expectation, keep synthetic examples separate from market evidence.
22. For conditional expectation, preserve the configuration used to obtain the displayed number.
23. For conditional expectation, record the source path of the implementation under test.
24. For conditional expectation, add a negative test for an invalid unit or scale.
25. For conditional expectation, add a boundary test for zero exposure or zero horizon.
26. For conditional expectation, add an invariant test for the mathematical relationship.
27. For conditional expectation, compare a library result with an independent reference.
28. For conditional expectation, explain which assumption controls uncertainty.
29. For conditional expectation, explain which assumption controls economic interpretation.
30. For conditional expectation, identify one condition that would falsify the model.
31. For conditional expectation, state whether the conclusion is conditional or empirical.
32. For conditional expectation, state whether the result is local, asymptotic, or global.
33. For conditional expectation, check whether rescaling changes the reported units.
34. For conditional expectation, check whether annualization uses the declared sampling frequency.
35. For conditional expectation, check whether the sample selection could introduce survivorship.
36. For conditional expectation, check whether the evaluation could leak future labels.
37. For conditional expectation, save the output artifact with a deterministic identifier.
38. For conditional expectation, re-run the calculation from a clean environment.
39. For conditional expectation, compare the clean result with the local result.
40. For conditional expectation, preserve a failure report when a gate rejects the input.
41. For conditional expectation, do not replace a failed assumption with a convenient default.
42. For conditional expectation, use the result to answer the stated question and no broader question.
43. For conditional expectation, write the next competence exercise as a measurable calculation.
