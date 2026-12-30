# Linear Odes

## Objective

This note derives linear ODEs from first principles using `x'(t)=-κx(t), x(0)=x₀`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Derivation

1. Start with `x(t)=x₀exp(-κt)`.

2. Start with `x(t+Δ)=exp(-κΔ)x(t)`.

3. Start with `τ=1/κ`.

4. Start with `d(x²)/dt=-2κx²`.

5. Start with `Euler: x_{n+1}=(1-κΔt)x_n`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Delimited mathematical form

$$\text{Central identity: } x(t)=x₀exp(-κt)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.9-odes-and-dynamical-systems-notes-01-odes-and-dynamical-systems`).

## Additional worked checks for Linear Odes

For linear odes, calculate the output with the reference input and write the unit beside the result.
For linear odes, repeat the calculation after increasing the first input by one percent.
For linear odes, compare the absolute response with the response measured in relative units.
For linear odes, identify the parameter that controls scale and the parameter that controls direction.
For linear odes, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For linear odes, verify that the data timestamp precedes the decision timestamp.
For linear odes, test a zero-exposure case and record the expected limiting value.
For linear odes, test a negative or invalid input and require an explicit failure.
For linear odes, inspect whether rounding changes the sign of the final quantity.
For linear odes, preserve the unrounded intermediate value in the notebook output.
For linear odes, compare the implementation with a second independently written calculation.
For linear odes, report the tolerance before comparing floating-point values.
For linear odes, record the random seed only when a random draw is actually used.
For linear odes, document the sample frequency and timezone in the experiment metadata.
For linear odes, distinguish a model assumption from a fact observed in data.
For linear odes, explain which failure mode would make the formula economically misleading.
For linear odes, add a sensitivity row for a small positive perturbation.
For linear odes, add a sensitivity row for a small negative perturbation.
For linear odes, verify that units remain consistent after annualization or rescaling.
For linear odes, state whether dependence between observations changes the uncertainty calculation.
For linear odes, identify a possible look-ahead path and the timestamp check that blocks it.
For linear odes, identify a possible survivorship path and the universe check that blocks it.
For linear odes, state what synthetic data can test and what it cannot establish.
For linear odes, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For linear odes, write one unit test for a known analytical value.
For linear odes, write one invariant test for a boundary or conservation relationship.
For linear odes, write one negative test for malformed input.
For linear odes, store the configuration hash beside the output artifact.
For linear odes, reproduce the calculation from a clean checkout before interpreting it.
For linear odes, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Linear Odes

1. For linear odes, define the target before looking at any computed output.
2. For linear odes, write the input vector and preserve its ordering.
3. For linear odes, record whether each quantity is a level, return, rate, price, or probability.
4. For linear odes, state the time unit and the endpoint convention.
5. For linear odes, separate deterministic arithmetic from random sampling.
6. For linear odes, use a reference value that can be computed by hand.
7. For linear odes, calculate the numerator before calculating the denominator.
8. For linear odes, check the denominator is finite and non-zero.
9. For linear odes, retain sufficient precision for the final comparison.
10. For linear odes, compare the sign with the economic interpretation.
11. For linear odes, check the magnitude against a boundary case.
12. For linear odes, perturb the first input and record the directional response.
13. For linear odes, perturb the second input and record the directional response.
14. For linear odes, repeat the calculation with a different representation of the same input.
15. For linear odes, report the absolute difference from the reference calculation.
16. For linear odes, report the relative difference when the reference is non-zero.
17. For linear odes, set the declared tolerance before running the assertion.
18. For linear odes, reject non-finite values instead of converting them to zero.
19. For linear odes, reject missing timestamps instead of inferring them from row order.
20. For linear odes, reject a future information field at the decision boundary.
21. For linear odes, keep synthetic examples separate from market evidence.
22. For linear odes, preserve the configuration used to obtain the displayed number.
23. For linear odes, record the source path of the implementation under test.
24. For linear odes, add a negative test for an invalid unit or scale.
25. For linear odes, add a boundary test for zero exposure or zero horizon.
26. For linear odes, add an invariant test for the mathematical relationship.
27. For linear odes, compare a library result with an independent reference.
28. For linear odes, explain which assumption controls uncertainty.
29. For linear odes, explain which assumption controls economic interpretation.
30. For linear odes, identify one condition that would falsify the model.
31. For linear odes, state whether the conclusion is conditional or empirical.
32. For linear odes, state whether the result is local, asymptotic, or global.
33. For linear odes, check whether rescaling changes the reported units.
34. For linear odes, check whether annualization uses the declared sampling frequency.
35. For linear odes, check whether the sample selection could introduce survivorship.
36. For linear odes, check whether the evaluation could leak future labels.
37. For linear odes, save the output artifact with a deterministic identifier.
38. For linear odes, re-run the calculation from a clean environment.
39. For linear odes, compare the clean result with the local result.
40. For linear odes, preserve a failure report when a gate rejects the input.
41. For linear odes, do not replace a failed assumption with a convenient default.
42. For linear odes, use the result to answer the stated question and no broader question.
43. For linear odes, write the next competence exercise as a measurable calculation.
