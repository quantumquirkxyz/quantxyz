# Convexity And Kkt

## Objective

This note derives convexity and KKT from first principles using `min (x-2)² subject to x≥1`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Derivation

1. Start with `L=(x-2)²+λ(1-x)`.

2. Start with `∂ₓL=2(x-2)-λ=0`.

3. Start with `λ≥0 and x-1≥0`.

4. Start with `λ(x-1)=0`.

5. Start with `x*=2, λ*=0`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Delimited mathematical form

$$\text{Central identity: } L=(x-2)²+λ(1-x)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.8-convexity-and-kkt-notes-01-convexity-and-kkt`).

## Additional worked checks for Convexity And Kkt

For convexity and kkt, calculate the output with the reference input and write the unit beside the result.
For convexity and kkt, repeat the calculation after increasing the first input by one percent.
For convexity and kkt, compare the absolute response with the response measured in relative units.
For convexity and kkt, identify the parameter that controls scale and the parameter that controls direction.
For convexity and kkt, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For convexity and kkt, verify that the data timestamp precedes the decision timestamp.
For convexity and kkt, test a zero-exposure case and record the expected limiting value.
For convexity and kkt, test a negative or invalid input and require an explicit failure.
For convexity and kkt, inspect whether rounding changes the sign of the final quantity.
For convexity and kkt, preserve the unrounded intermediate value in the notebook output.
For convexity and kkt, compare the implementation with a second independently written calculation.
For convexity and kkt, report the tolerance before comparing floating-point values.
For convexity and kkt, record the random seed only when a random draw is actually used.
For convexity and kkt, document the sample frequency and timezone in the experiment metadata.
For convexity and kkt, distinguish a model assumption from a fact observed in data.
For convexity and kkt, explain which failure mode would make the formula economically misleading.
For convexity and kkt, add a sensitivity row for a small positive perturbation.
For convexity and kkt, add a sensitivity row for a small negative perturbation.
For convexity and kkt, verify that units remain consistent after annualization or rescaling.
For convexity and kkt, state whether dependence between observations changes the uncertainty calculation.
For convexity and kkt, identify a possible look-ahead path and the timestamp check that blocks it.
For convexity and kkt, identify a possible survivorship path and the universe check that blocks it.
For convexity and kkt, state what synthetic data can test and what it cannot establish.
For convexity and kkt, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For convexity and kkt, write one unit test for a known analytical value.
For convexity and kkt, write one invariant test for a boundary or conservation relationship.
For convexity and kkt, write one negative test for malformed input.
For convexity and kkt, store the configuration hash beside the output artifact.
For convexity and kkt, reproduce the calculation from a clean checkout before interpreting it.
For convexity and kkt, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Convexity And Kkt

1. For convexity and kkt, define the target before looking at any computed output.
2. For convexity and kkt, write the input vector and preserve its ordering.
3. For convexity and kkt, record whether each quantity is a level, return, rate, price, or probability.
4. For convexity and kkt, state the time unit and the endpoint convention.
5. For convexity and kkt, separate deterministic arithmetic from random sampling.
6. For convexity and kkt, use a reference value that can be computed by hand.
7. For convexity and kkt, calculate the numerator before calculating the denominator.
8. For convexity and kkt, check the denominator is finite and non-zero.
9. For convexity and kkt, retain sufficient precision for the final comparison.
10. For convexity and kkt, compare the sign with the economic interpretation.
11. For convexity and kkt, check the magnitude against a boundary case.
12. For convexity and kkt, perturb the first input and record the directional response.
13. For convexity and kkt, perturb the second input and record the directional response.
14. For convexity and kkt, repeat the calculation with a different representation of the same input.
15. For convexity and kkt, report the absolute difference from the reference calculation.
16. For convexity and kkt, report the relative difference when the reference is non-zero.
17. For convexity and kkt, set the declared tolerance before running the assertion.
18. For convexity and kkt, reject non-finite values instead of converting them to zero.
19. For convexity and kkt, reject missing timestamps instead of inferring them from row order.
20. For convexity and kkt, reject a future information field at the decision boundary.
21. For convexity and kkt, keep synthetic examples separate from market evidence.
22. For convexity and kkt, preserve the configuration used to obtain the displayed number.
23. For convexity and kkt, record the source path of the implementation under test.
24. For convexity and kkt, add a negative test for an invalid unit or scale.
25. For convexity and kkt, add a boundary test for zero exposure or zero horizon.
26. For convexity and kkt, add an invariant test for the mathematical relationship.
27. For convexity and kkt, compare a library result with an independent reference.
28. For convexity and kkt, explain which assumption controls uncertainty.
29. For convexity and kkt, explain which assumption controls economic interpretation.
30. For convexity and kkt, identify one condition that would falsify the model.
31. For convexity and kkt, state whether the conclusion is conditional or empirical.
32. For convexity and kkt, state whether the result is local, asymptotic, or global.
33. For convexity and kkt, check whether rescaling changes the reported units.
34. For convexity and kkt, check whether annualization uses the declared sampling frequency.
35. For convexity and kkt, check whether the sample selection could introduce survivorship.
36. For convexity and kkt, check whether the evaluation could leak future labels.
37. For convexity and kkt, save the output artifact with a deterministic identifier.
38. For convexity and kkt, re-run the calculation from a clean environment.
39. For convexity and kkt, compare the clean result with the local result.
40. For convexity and kkt, preserve a failure report when a gate rejects the input.
41. For convexity and kkt, do not replace a failed assumption with a convenient default.
42. For convexity and kkt, use the result to answer the stated question and no broader question.
43. For convexity and kkt, write the next competence exercise as a measurable calculation.
