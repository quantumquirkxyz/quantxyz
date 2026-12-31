# Portfolio Quadratic Forms

## Objective

This note derives portfolio quadratic forms from first principles using \(Σ=[[.04,.01],[.01,.09]], w=(.6,.4)\).
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Derivation

1. Start with \(Σw=(.028,.042)\).

2. Start with \(wᵀΣw=.0336\).

3. Start with \(σ_p=sqrt(.0336)\).

4. Start with \(∇_w(wᵀΣw)=2Σw\).

5. Start with \(det(Σ)=.0035>0\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Delimited mathematical form

$\text{Central identity: } Σw=(.028,.042)$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-notes-01-linear-algebra-and-conditioning`).

## Additional worked checks for Portfolio Quadratic Forms

For portfolio quadratic forms, calculate the output with the reference input and write the unit beside the result.
For portfolio quadratic forms, repeat the calculation after increasing the first input by one percent.
For portfolio quadratic forms, compare the absolute response with the response measured in relative units.
For portfolio quadratic forms, identify the parameter that controls scale and the parameter that controls direction.
For portfolio quadratic forms, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For portfolio quadratic forms, verify that the data timestamp precedes the decision timestamp.
For portfolio quadratic forms, test a zero-exposure case and record the expected limiting value.
For portfolio quadratic forms, test a negative or invalid input and require an explicit failure.
For portfolio quadratic forms, inspect whether rounding changes the sign of the final quantity.
For portfolio quadratic forms, preserve the unrounded intermediate value in the notebook output.
For portfolio quadratic forms, compare the implementation with a second independently written calculation.
For portfolio quadratic forms, report the tolerance before comparing floating-point values.
For portfolio quadratic forms, record the random seed only when a random draw is actually used.
For portfolio quadratic forms, document the sample frequency and timezone in the experiment metadata.
For portfolio quadratic forms, distinguish a model assumption from a fact observed in data.
For portfolio quadratic forms, explain which failure mode would make the formula economically misleading.
For portfolio quadratic forms, add a sensitivity row for a small positive perturbation.
For portfolio quadratic forms, add a sensitivity row for a small negative perturbation.
For portfolio quadratic forms, verify that units remain consistent after annualization or rescaling.
For portfolio quadratic forms, state whether dependence between observations changes the uncertainty calculation.
For portfolio quadratic forms, identify a possible look-ahead path and the timestamp check that blocks it.
For portfolio quadratic forms, identify a possible survivorship path and the universe check that blocks it.
For portfolio quadratic forms, state what synthetic data can test and what it cannot establish.
For portfolio quadratic forms, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For portfolio quadratic forms, write one unit test for a known analytical value.
For portfolio quadratic forms, write one invariant test for a boundary or conservation relationship.
For portfolio quadratic forms, write one negative test for malformed input.
For portfolio quadratic forms, store the configuration hash beside the output artifact.
For portfolio quadratic forms, reproduce the calculation from a clean checkout before interpreting it.
For portfolio quadratic forms, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Portfolio Quadratic Forms

1. For portfolio quadratic forms, define the target before looking at any computed output.
2. For portfolio quadratic forms, write the input vector and preserve its ordering.
3. For portfolio quadratic forms, record whether each quantity is a level, return, rate, price, or probability.
4. For portfolio quadratic forms, state the time unit and the endpoint convention.
5. For portfolio quadratic forms, separate deterministic arithmetic from random sampling.
6. For portfolio quadratic forms, use a reference value that can be computed by hand.
7. For portfolio quadratic forms, calculate the numerator before calculating the denominator.
8. For portfolio quadratic forms, check the denominator is finite and non-zero.
9. For portfolio quadratic forms, retain sufficient precision for the final comparison.
10. For portfolio quadratic forms, compare the sign with the economic interpretation.
11. For portfolio quadratic forms, check the magnitude against a boundary case.
12. For portfolio quadratic forms, perturb the first input and record the directional response.
13. For portfolio quadratic forms, perturb the second input and record the directional response.
14. For portfolio quadratic forms, repeat the calculation with a different representation of the same input.
15. For portfolio quadratic forms, report the absolute difference from the reference calculation.
16. For portfolio quadratic forms, report the relative difference when the reference is non-zero.
17. For portfolio quadratic forms, set the declared tolerance before running the assertion.
18. For portfolio quadratic forms, reject non-finite values instead of converting them to zero.
19. For portfolio quadratic forms, reject missing timestamps instead of inferring them from row order.
20. For portfolio quadratic forms, reject a future information field at the decision boundary.
21. For portfolio quadratic forms, keep synthetic examples separate from market evidence.
22. For portfolio quadratic forms, preserve the configuration used to obtain the displayed number.
23. For portfolio quadratic forms, record the source path of the implementation under test.
24. For portfolio quadratic forms, add a negative test for an invalid unit or scale.
25. For portfolio quadratic forms, add a boundary test for zero exposure or zero horizon.
26. For portfolio quadratic forms, add an invariant test for the mathematical relationship.
27. For portfolio quadratic forms, compare a library result with an independent reference.
28. For portfolio quadratic forms, explain which assumption controls uncertainty.
29. For portfolio quadratic forms, explain which assumption controls economic interpretation.
30. For portfolio quadratic forms, identify one condition that would falsify the model.
31. For portfolio quadratic forms, state whether the conclusion is conditional or empirical.
32. For portfolio quadratic forms, state whether the result is local, asymptotic, or global.
33. For portfolio quadratic forms, check whether rescaling changes the reported units.
34. For portfolio quadratic forms, check whether annualization uses the declared sampling frequency.
35. For portfolio quadratic forms, check whether the sample selection could introduce survivorship.
36. For portfolio quadratic forms, check whether the evaluation could leak future labels.
37. For portfolio quadratic forms, save the output artifact with a deterministic identifier.
38. For portfolio quadratic forms, re-run the calculation from a clean environment.
39. For portfolio quadratic forms, compare the clean result with the local result.
40. For portfolio quadratic forms, preserve a failure report when a gate rejects the input.
41. For portfolio quadratic forms, do not replace a failed assumption with a convenient default.
42. For portfolio quadratic forms, use the result to answer the stated question and no broader question.
43. For portfolio quadratic forms, write the next competence exercise as a measurable calculation.
