# Taylor Approximation

## Objective

This note derives Taylor approximation from first principles using `f(x)=log(1+x)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Derivation

1. Start with `f'(x)=1/(1+x)`.

2. Start with `f''(x)=-1/(1+x)²`.

3. Start with `f'''(x)=2/(1+x)³`.

4. Start with `T₂(x)=x-x²/2`.

5. Start with `R₂(x)=f'''(ξ)x³/6`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Delimited mathematical form

$$\text{Central identity: } f'(x)=1/(1+x)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.3-taylor-series-notes-01-taylor-series`).

## Additional worked checks for Taylor Approximation

For taylor approximation, calculate the output with the reference input and write the unit beside the result.
For taylor approximation, repeat the calculation after increasing the first input by one percent.
For taylor approximation, compare the absolute response with the response measured in relative units.
For taylor approximation, identify the parameter that controls scale and the parameter that controls direction.
For taylor approximation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For taylor approximation, verify that the data timestamp precedes the decision timestamp.
For taylor approximation, test a zero-exposure case and record the expected limiting value.
For taylor approximation, test a negative or invalid input and require an explicit failure.
For taylor approximation, inspect whether rounding changes the sign of the final quantity.
For taylor approximation, preserve the unrounded intermediate value in the notebook output.
For taylor approximation, compare the implementation with a second independently written calculation.
For taylor approximation, report the tolerance before comparing floating-point values.
For taylor approximation, record the random seed only when a random draw is actually used.
For taylor approximation, document the sample frequency and timezone in the experiment metadata.
For taylor approximation, distinguish a model assumption from a fact observed in data.
For taylor approximation, explain which failure mode would make the formula economically misleading.
For taylor approximation, add a sensitivity row for a small positive perturbation.
For taylor approximation, add a sensitivity row for a small negative perturbation.
For taylor approximation, verify that units remain consistent after annualization or rescaling.
For taylor approximation, state whether dependence between observations changes the uncertainty calculation.
For taylor approximation, identify a possible look-ahead path and the timestamp check that blocks it.
For taylor approximation, identify a possible survivorship path and the universe check that blocks it.
For taylor approximation, state what synthetic data can test and what it cannot establish.
For taylor approximation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For taylor approximation, write one unit test for a known analytical value.
For taylor approximation, write one invariant test for a boundary or conservation relationship.
For taylor approximation, write one negative test for malformed input.
For taylor approximation, store the configuration hash beside the output artifact.
For taylor approximation, reproduce the calculation from a clean checkout before interpreting it.
For taylor approximation, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Taylor Approximation

1. For taylor approximation, define the target before looking at any computed output.
2. For taylor approximation, write the input vector and preserve its ordering.
3. For taylor approximation, record whether each quantity is a level, return, rate, price, or probability.
4. For taylor approximation, state the time unit and the endpoint convention.
5. For taylor approximation, separate deterministic arithmetic from random sampling.
6. For taylor approximation, use a reference value that can be computed by hand.
7. For taylor approximation, calculate the numerator before calculating the denominator.
8. For taylor approximation, check the denominator is finite and non-zero.
9. For taylor approximation, retain sufficient precision for the final comparison.
10. For taylor approximation, compare the sign with the economic interpretation.
11. For taylor approximation, check the magnitude against a boundary case.
12. For taylor approximation, perturb the first input and record the directional response.
13. For taylor approximation, perturb the second input and record the directional response.
14. For taylor approximation, repeat the calculation with a different representation of the same input.
15. For taylor approximation, report the absolute difference from the reference calculation.
16. For taylor approximation, report the relative difference when the reference is non-zero.
17. For taylor approximation, set the declared tolerance before running the assertion.
18. For taylor approximation, reject non-finite values instead of converting them to zero.
19. For taylor approximation, reject missing timestamps instead of inferring them from row order.
20. For taylor approximation, reject a future information field at the decision boundary.
21. For taylor approximation, keep synthetic examples separate from market evidence.
22. For taylor approximation, preserve the configuration used to obtain the displayed number.
23. For taylor approximation, record the source path of the implementation under test.
24. For taylor approximation, add a negative test for an invalid unit or scale.
25. For taylor approximation, add a boundary test for zero exposure or zero horizon.
26. For taylor approximation, add an invariant test for the mathematical relationship.
27. For taylor approximation, compare a library result with an independent reference.
28. For taylor approximation, explain which assumption controls uncertainty.
29. For taylor approximation, explain which assumption controls economic interpretation.
30. For taylor approximation, identify one condition that would falsify the model.
31. For taylor approximation, state whether the conclusion is conditional or empirical.
32. For taylor approximation, state whether the result is local, asymptotic, or global.
33. For taylor approximation, check whether rescaling changes the reported units.
34. For taylor approximation, check whether annualization uses the declared sampling frequency.
35. For taylor approximation, check whether the sample selection could introduce survivorship.
36. For taylor approximation, check whether the evaluation could leak future labels.
37. For taylor approximation, save the output artifact with a deterministic identifier.
38. For taylor approximation, re-run the calculation from a clean environment.
39. For taylor approximation, compare the clean result with the local result.
40. For taylor approximation, preserve a failure report when a gate rejects the input.
41. For taylor approximation, do not replace a failed assumption with a convenient default.
42. For taylor approximation, use the result to answer the stated question and no broader question.
43. For taylor approximation, write the next competence exercise as a measurable calculation.
