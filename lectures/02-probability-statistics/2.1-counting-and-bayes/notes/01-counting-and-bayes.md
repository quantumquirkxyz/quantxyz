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

2. Start with `P(A|+)=P(+|A)P(A)/P(+)`.

3. Start with `P(A|+)=.018/.116=.15517`.

4. Start with `posterior odds=prior odds×likelihood ratio`.

5. Start with `posterior odds=.15517/.84483=.1837`.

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

## Additional worked checks for Bayes Theorem

For bayes theorem, calculate the output with the reference input and write the unit beside the result.
For bayes theorem, repeat the calculation after increasing the first input by one percent.
For bayes theorem, compare the absolute response with the response measured in relative units.
For bayes theorem, identify the parameter that controls scale and the parameter that controls direction.
For bayes theorem, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For bayes theorem, verify that the data timestamp precedes the decision timestamp.
For bayes theorem, test a zero-exposure case and record the expected limiting value.
For bayes theorem, test a negative or invalid input and require an explicit failure.
For bayes theorem, inspect whether rounding changes the sign of the final quantity.
For bayes theorem, preserve the unrounded intermediate value in the notebook output.
For bayes theorem, compare the implementation with a second independently written calculation.
For bayes theorem, report the tolerance before comparing floating-point values.
For bayes theorem, record the random seed only when a random draw is actually used.
For bayes theorem, document the sample frequency and timezone in the experiment metadata.
For bayes theorem, distinguish a model assumption from a fact observed in data.
For bayes theorem, explain which failure mode would make the formula economically misleading.
For bayes theorem, add a sensitivity row for a small positive perturbation.
For bayes theorem, add a sensitivity row for a small negative perturbation.
For bayes theorem, verify that units remain consistent after annualization or rescaling.
For bayes theorem, state whether dependence between observations changes the uncertainty calculation.
For bayes theorem, identify a possible look-ahead path and the timestamp check that blocks it.
For bayes theorem, identify a possible survivorship path and the universe check that blocks it.
For bayes theorem, state what synthetic data can test and what it cannot establish.
For bayes theorem, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For bayes theorem, write one unit test for a known analytical value.
For bayes theorem, write one invariant test for a boundary or conservation relationship.
For bayes theorem, write one negative test for malformed input.
For bayes theorem, store the configuration hash beside the output artifact.
For bayes theorem, reproduce the calculation from a clean checkout before interpreting it.
For bayes theorem, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Bayes Theorem

1. For bayes theorem, define the target before looking at any computed output.
2. For bayes theorem, write the input vector and preserve its ordering.
3. For bayes theorem, record whether each quantity is a level, return, rate, price, or probability.
4. For bayes theorem, state the time unit and the endpoint convention.
5. For bayes theorem, separate deterministic arithmetic from random sampling.
6. For bayes theorem, use a reference value that can be computed by hand.
7. For bayes theorem, calculate the numerator before calculating the denominator.
8. For bayes theorem, check the denominator is finite and non-zero.
9. For bayes theorem, retain sufficient precision for the final comparison.
10. For bayes theorem, compare the sign with the economic interpretation.
11. For bayes theorem, check the magnitude against a boundary case.
12. For bayes theorem, perturb the first input and record the directional response.
13. For bayes theorem, perturb the second input and record the directional response.
14. For bayes theorem, repeat the calculation with a different representation of the same input.
15. For bayes theorem, report the absolute difference from the reference calculation.
16. For bayes theorem, report the relative difference when the reference is non-zero.
17. For bayes theorem, set the declared tolerance before running the assertion.
18. For bayes theorem, reject non-finite values instead of converting them to zero.
19. For bayes theorem, reject missing timestamps instead of inferring them from row order.
20. For bayes theorem, reject a future information field at the decision boundary.
21. For bayes theorem, keep synthetic examples separate from market evidence.
22. For bayes theorem, preserve the configuration used to obtain the displayed number.
23. For bayes theorem, record the source path of the implementation under test.
24. For bayes theorem, add a negative test for an invalid unit or scale.
25. For bayes theorem, add a boundary test for zero exposure or zero horizon.
26. For bayes theorem, add an invariant test for the mathematical relationship.
27. For bayes theorem, compare a library result with an independent reference.
28. For bayes theorem, explain which assumption controls uncertainty.
29. For bayes theorem, explain which assumption controls economic interpretation.
30. For bayes theorem, identify one condition that would falsify the model.
31. For bayes theorem, state whether the conclusion is conditional or empirical.
32. For bayes theorem, state whether the result is local, asymptotic, or global.
33. For bayes theorem, check whether rescaling changes the reported units.
34. For bayes theorem, check whether annualization uses the declared sampling frequency.
35. For bayes theorem, check whether the sample selection could introduce survivorship.
36. For bayes theorem, check whether the evaluation could leak future labels.
37. For bayes theorem, save the output artifact with a deterministic identifier.
38. For bayes theorem, re-run the calculation from a clean environment.
39. For bayes theorem, compare the clean result with the local result.
40. For bayes theorem, preserve a failure report when a gate rejects the input.
41. For bayes theorem, do not replace a failed assumption with a convenient default.
42. For bayes theorem, use the result to answer the stated question and no broader question.
43. For bayes theorem, write the next competence exercise as a measurable calculation.
