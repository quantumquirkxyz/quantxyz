# Multivariable Calculus

## Objective

This note derives multivariable calculus from first principles using `g(x,y)=x²y+sin(xy)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Derivation

1. Start with `∂ₓg=2xy+y cos(xy)`.

2. Start with `∂ᵧg=x²+x cos(xy)`.

3. Start with `dg=∇g·d(x,y)`.

4. Start with `H_{11}=2y-y²sin(xy)`.

5. Start with `d(A⁻¹)=-A⁻¹(dA)A⁻¹`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Delimited mathematical form

$$\text{Central identity: } ∂ₓg=2xy+y cos(xy)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.7-multivariable-and-matrix-calculus-notes-01-multivariable-and-matrix-calculus`).

## Additional worked checks for Multivariable Calculus

For multivariable calculus, calculate the output with the reference input and write the unit beside the result.
For multivariable calculus, repeat the calculation after increasing the first input by one percent.
For multivariable calculus, compare the absolute response with the response measured in relative units.
For multivariable calculus, identify the parameter that controls scale and the parameter that controls direction.
For multivariable calculus, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For multivariable calculus, verify that the data timestamp precedes the decision timestamp.
For multivariable calculus, test a zero-exposure case and record the expected limiting value.
For multivariable calculus, test a negative or invalid input and require an explicit failure.
For multivariable calculus, inspect whether rounding changes the sign of the final quantity.
For multivariable calculus, preserve the unrounded intermediate value in the notebook output.
For multivariable calculus, compare the implementation with a second independently written calculation.
For multivariable calculus, report the tolerance before comparing floating-point values.
For multivariable calculus, record the random seed only when a random draw is actually used.
For multivariable calculus, document the sample frequency and timezone in the experiment metadata.
For multivariable calculus, distinguish a model assumption from a fact observed in data.
For multivariable calculus, explain which failure mode would make the formula economically misleading.
For multivariable calculus, add a sensitivity row for a small positive perturbation.
For multivariable calculus, add a sensitivity row for a small negative perturbation.
For multivariable calculus, verify that units remain consistent after annualization or rescaling.
For multivariable calculus, state whether dependence between observations changes the uncertainty calculation.
For multivariable calculus, identify a possible look-ahead path and the timestamp check that blocks it.
For multivariable calculus, identify a possible survivorship path and the universe check that blocks it.
For multivariable calculus, state what synthetic data can test and what it cannot establish.
For multivariable calculus, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For multivariable calculus, write one unit test for a known analytical value.
For multivariable calculus, write one invariant test for a boundary or conservation relationship.
For multivariable calculus, write one negative test for malformed input.
For multivariable calculus, store the configuration hash beside the output artifact.
For multivariable calculus, reproduce the calculation from a clean checkout before interpreting it.
For multivariable calculus, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Multivariable Calculus

1. For multivariable calculus, define the target before looking at any computed output.
2. For multivariable calculus, write the input vector and preserve its ordering.
3. For multivariable calculus, record whether each quantity is a level, return, rate, price, or probability.
4. For multivariable calculus, state the time unit and the endpoint convention.
5. For multivariable calculus, separate deterministic arithmetic from random sampling.
6. For multivariable calculus, use a reference value that can be computed by hand.
7. For multivariable calculus, calculate the numerator before calculating the denominator.
8. For multivariable calculus, check the denominator is finite and non-zero.
9. For multivariable calculus, retain sufficient precision for the final comparison.
10. For multivariable calculus, compare the sign with the economic interpretation.
11. For multivariable calculus, check the magnitude against a boundary case.
12. For multivariable calculus, perturb the first input and record the directional response.
13. For multivariable calculus, perturb the second input and record the directional response.
14. For multivariable calculus, repeat the calculation with a different representation of the same input.
15. For multivariable calculus, report the absolute difference from the reference calculation.
16. For multivariable calculus, report the relative difference when the reference is non-zero.
17. For multivariable calculus, set the declared tolerance before running the assertion.
18. For multivariable calculus, reject non-finite values instead of converting them to zero.
19. For multivariable calculus, reject missing timestamps instead of inferring them from row order.
20. For multivariable calculus, reject a future information field at the decision boundary.
21. For multivariable calculus, keep synthetic examples separate from market evidence.
22. For multivariable calculus, preserve the configuration used to obtain the displayed number.
23. For multivariable calculus, record the source path of the implementation under test.
24. For multivariable calculus, add a negative test for an invalid unit or scale.
25. For multivariable calculus, add a boundary test for zero exposure or zero horizon.
26. For multivariable calculus, add an invariant test for the mathematical relationship.
27. For multivariable calculus, compare a library result with an independent reference.
28. For multivariable calculus, explain which assumption controls uncertainty.
29. For multivariable calculus, explain which assumption controls economic interpretation.
30. For multivariable calculus, identify one condition that would falsify the model.
31. For multivariable calculus, state whether the conclusion is conditional or empirical.
32. For multivariable calculus, state whether the result is local, asymptotic, or global.
33. For multivariable calculus, check whether rescaling changes the reported units.
34. For multivariable calculus, check whether annualization uses the declared sampling frequency.
35. For multivariable calculus, check whether the sample selection could introduce survivorship.
36. For multivariable calculus, check whether the evaluation could leak future labels.
37. For multivariable calculus, save the output artifact with a deterministic identifier.
38. For multivariable calculus, re-run the calculation from a clean environment.
39. For multivariable calculus, compare the clean result with the local result.
40. For multivariable calculus, preserve a failure report when a gate rejects the input.
41. For multivariable calculus, do not replace a failed assumption with a convenient default.
42. For multivariable calculus, use the result to answer the stated question and no broader question.
43. For multivariable calculus, write the next competence exercise as a measurable calculation.
