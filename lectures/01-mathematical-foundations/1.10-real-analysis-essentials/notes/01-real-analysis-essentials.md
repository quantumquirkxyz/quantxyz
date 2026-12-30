# Sequence Limits

## Objective

This note derives sequence limits from first principles using `a_n=(1+1/n)^n`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Derivation

1. Start with `log a_n=n log(1+1/n)`.

2. Start with `log(1+u)=u-u²/2+O(u³)`.

3. Start with `log a_n=1-1/(2n)+O(n⁻²)`.

4. Start with `a_n→e`.

5. Start with `|a_n-e|=O(n⁻¹)`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Delimited mathematical form

$$\text{Central identity: } log a_n=n log(1+1/n)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.10-real-analysis-essentials-notes-01-real-analysis-essentials`).

## Additional worked checks for Sequence Limits

For sequence limits, calculate the output with the reference input and write the unit beside the result.
For sequence limits, repeat the calculation after increasing the first input by one percent.
For sequence limits, compare the absolute response with the response measured in relative units.
For sequence limits, identify the parameter that controls scale and the parameter that controls direction.
For sequence limits, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For sequence limits, verify that the data timestamp precedes the decision timestamp.
For sequence limits, test a zero-exposure case and record the expected limiting value.
For sequence limits, test a negative or invalid input and require an explicit failure.
For sequence limits, inspect whether rounding changes the sign of the final quantity.
For sequence limits, preserve the unrounded intermediate value in the notebook output.
For sequence limits, compare the implementation with a second independently written calculation.
For sequence limits, report the tolerance before comparing floating-point values.
For sequence limits, record the random seed only when a random draw is actually used.
For sequence limits, document the sample frequency and timezone in the experiment metadata.
For sequence limits, distinguish a model assumption from a fact observed in data.
For sequence limits, explain which failure mode would make the formula economically misleading.
For sequence limits, add a sensitivity row for a small positive perturbation.
For sequence limits, add a sensitivity row for a small negative perturbation.
For sequence limits, verify that units remain consistent after annualization or rescaling.
For sequence limits, state whether dependence between observations changes the uncertainty calculation.
For sequence limits, identify a possible look-ahead path and the timestamp check that blocks it.
For sequence limits, identify a possible survivorship path and the universe check that blocks it.
For sequence limits, state what synthetic data can test and what it cannot establish.
For sequence limits, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For sequence limits, write one unit test for a known analytical value.
For sequence limits, write one invariant test for a boundary or conservation relationship.
For sequence limits, write one negative test for malformed input.
For sequence limits, store the configuration hash beside the output artifact.
For sequence limits, reproduce the calculation from a clean checkout before interpreting it.
For sequence limits, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Sequence Limits

1. For sequence limits, define the target before looking at any computed output.
2. For sequence limits, write the input vector and preserve its ordering.
3. For sequence limits, record whether each quantity is a level, return, rate, price, or probability.
4. For sequence limits, state the time unit and the endpoint convention.
5. For sequence limits, separate deterministic arithmetic from random sampling.
6. For sequence limits, use a reference value that can be computed by hand.
7. For sequence limits, calculate the numerator before calculating the denominator.
8. For sequence limits, check the denominator is finite and non-zero.
9. For sequence limits, retain sufficient precision for the final comparison.
10. For sequence limits, compare the sign with the economic interpretation.
11. For sequence limits, check the magnitude against a boundary case.
12. For sequence limits, perturb the first input and record the directional response.
13. For sequence limits, perturb the second input and record the directional response.
14. For sequence limits, repeat the calculation with a different representation of the same input.
15. For sequence limits, report the absolute difference from the reference calculation.
16. For sequence limits, report the relative difference when the reference is non-zero.
17. For sequence limits, set the declared tolerance before running the assertion.
18. For sequence limits, reject non-finite values instead of converting them to zero.
19. For sequence limits, reject missing timestamps instead of inferring them from row order.
20. For sequence limits, reject a future information field at the decision boundary.
21. For sequence limits, keep synthetic examples separate from market evidence.
22. For sequence limits, preserve the configuration used to obtain the displayed number.
23. For sequence limits, record the source path of the implementation under test.
24. For sequence limits, add a negative test for an invalid unit or scale.
25. For sequence limits, add a boundary test for zero exposure or zero horizon.
26. For sequence limits, add an invariant test for the mathematical relationship.
27. For sequence limits, compare a library result with an independent reference.
28. For sequence limits, explain which assumption controls uncertainty.
29. For sequence limits, explain which assumption controls economic interpretation.
30. For sequence limits, identify one condition that would falsify the model.
31. For sequence limits, state whether the conclusion is conditional or empirical.
32. For sequence limits, state whether the result is local, asymptotic, or global.
33. For sequence limits, check whether rescaling changes the reported units.
34. For sequence limits, check whether annualization uses the declared sampling frequency.
35. For sequence limits, check whether the sample selection could introduce survivorship.
36. For sequence limits, check whether the evaluation could leak future labels.
37. For sequence limits, save the output artifact with a deterministic identifier.
38. For sequence limits, re-run the calculation from a clean environment.
39. For sequence limits, compare the clean result with the local result.
40. For sequence limits, preserve a failure report when a gate rejects the input.
41. For sequence limits, do not replace a failed assumption with a convenient default.
42. For sequence limits, use the result to answer the stated question and no broader question.
43. For sequence limits, write the next competence exercise as a measurable calculation.
