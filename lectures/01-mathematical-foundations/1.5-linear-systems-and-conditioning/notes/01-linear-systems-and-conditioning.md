# Linear Systems

## Objective

This note derives linear systems from first principles using `A=[[2,1],[1,3]], b=(1,2)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Derivation

1. Start with `det(A)=5`.

2. Start with `A⁻¹=1/5[[3,-1],[-1,2]]`.

3. Start with `x=A⁻¹b=(1/5,3/5)`.

4. Start with `κ₂(A)=||A||₂||A⁻¹||₂`.

5. Start with `δx≈A⁻¹(δb-δAx)`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Delimited mathematical form

$$\text{Central identity: } det(A)=5$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.5-linear-systems-and-conditioning-notes-01-linear-systems-and-conditioning`).

## Additional worked checks for Linear Systems

For linear systems, calculate the output with the reference input and write the unit beside the result.
For linear systems, repeat the calculation after increasing the first input by one percent.
For linear systems, compare the absolute response with the response measured in relative units.
For linear systems, identify the parameter that controls scale and the parameter that controls direction.
For linear systems, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For linear systems, verify that the data timestamp precedes the decision timestamp.
For linear systems, test a zero-exposure case and record the expected limiting value.
For linear systems, test a negative or invalid input and require an explicit failure.
For linear systems, inspect whether rounding changes the sign of the final quantity.
For linear systems, preserve the unrounded intermediate value in the notebook output.
For linear systems, compare the implementation with a second independently written calculation.
For linear systems, report the tolerance before comparing floating-point values.
For linear systems, record the random seed only when a random draw is actually used.
For linear systems, document the sample frequency and timezone in the experiment metadata.
For linear systems, distinguish a model assumption from a fact observed in data.
For linear systems, explain which failure mode would make the formula economically misleading.
For linear systems, add a sensitivity row for a small positive perturbation.
For linear systems, add a sensitivity row for a small negative perturbation.
For linear systems, verify that units remain consistent after annualization or rescaling.
For linear systems, state whether dependence between observations changes the uncertainty calculation.
For linear systems, identify a possible look-ahead path and the timestamp check that blocks it.
For linear systems, identify a possible survivorship path and the universe check that blocks it.
For linear systems, state what synthetic data can test and what it cannot establish.
For linear systems, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For linear systems, write one unit test for a known analytical value.
For linear systems, write one invariant test for a boundary or conservation relationship.
For linear systems, write one negative test for malformed input.
For linear systems, store the configuration hash beside the output artifact.
For linear systems, reproduce the calculation from a clean checkout before interpreting it.
For linear systems, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Linear Systems

1. For linear systems, define the target before looking at any computed output.
2. For linear systems, write the input vector and preserve its ordering.
3. For linear systems, record whether each quantity is a level, return, rate, price, or probability.
4. For linear systems, state the time unit and the endpoint convention.
5. For linear systems, separate deterministic arithmetic from random sampling.
6. For linear systems, use a reference value that can be computed by hand.
7. For linear systems, calculate the numerator before calculating the denominator.
8. For linear systems, check the denominator is finite and non-zero.
9. For linear systems, retain sufficient precision for the final comparison.
10. For linear systems, compare the sign with the economic interpretation.
11. For linear systems, check the magnitude against a boundary case.
12. For linear systems, perturb the first input and record the directional response.
13. For linear systems, perturb the second input and record the directional response.
14. For linear systems, repeat the calculation with a different representation of the same input.
15. For linear systems, report the absolute difference from the reference calculation.
16. For linear systems, report the relative difference when the reference is non-zero.
17. For linear systems, set the declared tolerance before running the assertion.
18. For linear systems, reject non-finite values instead of converting them to zero.
19. For linear systems, reject missing timestamps instead of inferring them from row order.
20. For linear systems, reject a future information field at the decision boundary.
21. For linear systems, keep synthetic examples separate from market evidence.
22. For linear systems, preserve the configuration used to obtain the displayed number.
23. For linear systems, record the source path of the implementation under test.
24. For linear systems, add a negative test for an invalid unit or scale.
25. For linear systems, add a boundary test for zero exposure or zero horizon.
26. For linear systems, add an invariant test for the mathematical relationship.
27. For linear systems, compare a library result with an independent reference.
28. For linear systems, explain which assumption controls uncertainty.
29. For linear systems, explain which assumption controls economic interpretation.
30. For linear systems, identify one condition that would falsify the model.
31. For linear systems, state whether the conclusion is conditional or empirical.
32. For linear systems, state whether the result is local, asymptotic, or global.
33. For linear systems, check whether rescaling changes the reported units.
34. For linear systems, check whether annualization uses the declared sampling frequency.
35. For linear systems, check whether the sample selection could introduce survivorship.
36. For linear systems, check whether the evaluation could leak future labels.
37. For linear systems, save the output artifact with a deterministic identifier.
38. For linear systems, re-run the calculation from a clean environment.
39. For linear systems, compare the clean result with the local result.
40. For linear systems, preserve a failure report when a gate rejects the input.
41. For linear systems, do not replace a failed assumption with a convenient default.
42. For linear systems, use the result to answer the stated question and no broader question.
43. For linear systems, write the next competence exercise as a measurable calculation.
