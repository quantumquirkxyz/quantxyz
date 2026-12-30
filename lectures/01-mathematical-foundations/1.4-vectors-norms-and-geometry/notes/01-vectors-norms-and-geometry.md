# Vector Geometry

## Objective

This note derives vector geometry from first principles using `x=(2,-1), y=(1,3)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Derivation

1. Start with `x·y=-1`.

2. Start with `||x||=sqrt(5)`.

3. Start with `||y||=sqrt(10)`.

4. Start with `proj_y x=(x·y)/(y·y)y=-y/10`.

5. Start with `||x||²||y||²-(x·y)²=49`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Delimited mathematical form

$$\text{Central identity: } x·y=-1$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.4-vectors-norms-and-geometry-notes-01-vectors-norms-and-geometry`).

## Additional worked checks for Vector Geometry

For vector geometry, calculate the output with the reference input and write the unit beside the result.
For vector geometry, repeat the calculation after increasing the first input by one percent.
For vector geometry, compare the absolute response with the response measured in relative units.
For vector geometry, identify the parameter that controls scale and the parameter that controls direction.
For vector geometry, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For vector geometry, verify that the data timestamp precedes the decision timestamp.
For vector geometry, test a zero-exposure case and record the expected limiting value.
For vector geometry, test a negative or invalid input and require an explicit failure.
For vector geometry, inspect whether rounding changes the sign of the final quantity.
For vector geometry, preserve the unrounded intermediate value in the notebook output.
For vector geometry, compare the implementation with a second independently written calculation.
For vector geometry, report the tolerance before comparing floating-point values.
For vector geometry, record the random seed only when a random draw is actually used.
For vector geometry, document the sample frequency and timezone in the experiment metadata.
For vector geometry, distinguish a model assumption from a fact observed in data.
For vector geometry, explain which failure mode would make the formula economically misleading.
For vector geometry, add a sensitivity row for a small positive perturbation.
For vector geometry, add a sensitivity row for a small negative perturbation.
For vector geometry, verify that units remain consistent after annualization or rescaling.
For vector geometry, state whether dependence between observations changes the uncertainty calculation.
For vector geometry, identify a possible look-ahead path and the timestamp check that blocks it.
For vector geometry, identify a possible survivorship path and the universe check that blocks it.
For vector geometry, state what synthetic data can test and what it cannot establish.
For vector geometry, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For vector geometry, write one unit test for a known analytical value.
For vector geometry, write one invariant test for a boundary or conservation relationship.
For vector geometry, write one negative test for malformed input.
For vector geometry, store the configuration hash beside the output artifact.
For vector geometry, reproduce the calculation from a clean checkout before interpreting it.
For vector geometry, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Vector Geometry

1. For vector geometry, define the target before looking at any computed output.
2. For vector geometry, write the input vector and preserve its ordering.
3. For vector geometry, record whether each quantity is a level, return, rate, price, or probability.
4. For vector geometry, state the time unit and the endpoint convention.
5. For vector geometry, separate deterministic arithmetic from random sampling.
6. For vector geometry, use a reference value that can be computed by hand.
7. For vector geometry, calculate the numerator before calculating the denominator.
8. For vector geometry, check the denominator is finite and non-zero.
9. For vector geometry, retain sufficient precision for the final comparison.
10. For vector geometry, compare the sign with the economic interpretation.
11. For vector geometry, check the magnitude against a boundary case.
12. For vector geometry, perturb the first input and record the directional response.
13. For vector geometry, perturb the second input and record the directional response.
14. For vector geometry, repeat the calculation with a different representation of the same input.
15. For vector geometry, report the absolute difference from the reference calculation.
16. For vector geometry, report the relative difference when the reference is non-zero.
17. For vector geometry, set the declared tolerance before running the assertion.
18. For vector geometry, reject non-finite values instead of converting them to zero.
19. For vector geometry, reject missing timestamps instead of inferring them from row order.
20. For vector geometry, reject a future information field at the decision boundary.
21. For vector geometry, keep synthetic examples separate from market evidence.
22. For vector geometry, preserve the configuration used to obtain the displayed number.
23. For vector geometry, record the source path of the implementation under test.
24. For vector geometry, add a negative test for an invalid unit or scale.
25. For vector geometry, add a boundary test for zero exposure or zero horizon.
26. For vector geometry, add an invariant test for the mathematical relationship.
27. For vector geometry, compare a library result with an independent reference.
28. For vector geometry, explain which assumption controls uncertainty.
29. For vector geometry, explain which assumption controls economic interpretation.
30. For vector geometry, identify one condition that would falsify the model.
31. For vector geometry, state whether the conclusion is conditional or empirical.
32. For vector geometry, state whether the result is local, asymptotic, or global.
33. For vector geometry, check whether rescaling changes the reported units.
34. For vector geometry, check whether annualization uses the declared sampling frequency.
35. For vector geometry, check whether the sample selection could introduce survivorship.
36. For vector geometry, check whether the evaluation could leak future labels.
37. For vector geometry, save the output artifact with a deterministic identifier.
38. For vector geometry, re-run the calculation from a clean environment.
39. For vector geometry, compare the clean result with the local result.
40. For vector geometry, preserve a failure report when a gate rejects the input.
41. For vector geometry, do not replace a failed assumption with a convenient default.
42. For vector geometry, use the result to answer the stated question and no broader question.
43. For vector geometry, write the next competence exercise as a measurable calculation.
