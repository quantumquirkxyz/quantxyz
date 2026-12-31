# Transformed Random Variables

## Objective

This note derives transformed random variables from first principles using \(X~Uniform(0,1), Y=X²\).
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Derivation

1. Start with \(F_Y(y)=P(X≤sqrt(y))=sqrt(y)\).

2. Start with \(f_Y(y)=1/(2sqrt(y))\).

3. Start with \(E[Y]=∫₀¹x²dx=1/3\).

4. Start with \(E[Y²]=∫₀¹x⁴dx=1/5\).

5. Start with \(Var(Y)=1/5-1/9=4/45\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Delimited mathematical form

$\text{Central identity: } F_Y(y)=P(X≤sqrt(y))=sqrt(y)$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.2-random-variables-notes-01-random-variables`).

## Additional worked checks for Transformed Random Variables

For transformed random variables, calculate the output with the reference input and write the unit beside the result.
For transformed random variables, repeat the calculation after increasing the first input by one percent.
For transformed random variables, compare the absolute response with the response measured in relative units.
For transformed random variables, identify the parameter that controls scale and the parameter that controls direction.
For transformed random variables, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For transformed random variables, verify that the data timestamp precedes the decision timestamp.
For transformed random variables, test a zero-exposure case and record the expected limiting value.
For transformed random variables, test a negative or invalid input and require an explicit failure.
For transformed random variables, inspect whether rounding changes the sign of the final quantity.
For transformed random variables, preserve the unrounded intermediate value in the notebook output.
For transformed random variables, compare the implementation with a second independently written calculation.
For transformed random variables, report the tolerance before comparing floating-point values.
For transformed random variables, record the random seed only when a random draw is actually used.
For transformed random variables, document the sample frequency and timezone in the experiment metadata.
For transformed random variables, distinguish a model assumption from a fact observed in data.
For transformed random variables, explain which failure mode would make the formula economically misleading.
For transformed random variables, add a sensitivity row for a small positive perturbation.
For transformed random variables, add a sensitivity row for a small negative perturbation.
For transformed random variables, verify that units remain consistent after annualization or rescaling.
For transformed random variables, state whether dependence between observations changes the uncertainty calculation.
For transformed random variables, identify a possible look-ahead path and the timestamp check that blocks it.
For transformed random variables, identify a possible survivorship path and the universe check that blocks it.
For transformed random variables, state what synthetic data can test and what it cannot establish.
For transformed random variables, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For transformed random variables, write one unit test for a known analytical value.
For transformed random variables, write one invariant test for a boundary or conservation relationship.
For transformed random variables, write one negative test for malformed input.
For transformed random variables, store the configuration hash beside the output artifact.
For transformed random variables, reproduce the calculation from a clean checkout before interpreting it.
For transformed random variables, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Transformed Random Variables

1. For transformed random variables, define the target before looking at any computed output.
2. For transformed random variables, write the input vector and preserve its ordering.
3. For transformed random variables, record whether each quantity is a level, return, rate, price, or probability.
4. For transformed random variables, state the time unit and the endpoint convention.
5. For transformed random variables, separate deterministic arithmetic from random sampling.
6. For transformed random variables, use a reference value that can be computed by hand.
7. For transformed random variables, calculate the numerator before calculating the denominator.
8. For transformed random variables, check the denominator is finite and non-zero.
9. For transformed random variables, retain sufficient precision for the final comparison.
10. For transformed random variables, compare the sign with the economic interpretation.
11. For transformed random variables, check the magnitude against a boundary case.
12. For transformed random variables, perturb the first input and record the directional response.
13. For transformed random variables, perturb the second input and record the directional response.
14. For transformed random variables, repeat the calculation with a different representation of the same input.
15. For transformed random variables, report the absolute difference from the reference calculation.
16. For transformed random variables, report the relative difference when the reference is non-zero.
17. For transformed random variables, set the declared tolerance before running the assertion.
18. For transformed random variables, reject non-finite values instead of converting them to zero.
19. For transformed random variables, reject missing timestamps instead of inferring them from row order.
20. For transformed random variables, reject a future information field at the decision boundary.
21. For transformed random variables, keep synthetic examples separate from market evidence.
22. For transformed random variables, preserve the configuration used to obtain the displayed number.
23. For transformed random variables, record the source path of the implementation under test.
24. For transformed random variables, add a negative test for an invalid unit or scale.
25. For transformed random variables, add a boundary test for zero exposure or zero horizon.
26. For transformed random variables, add an invariant test for the mathematical relationship.
27. For transformed random variables, compare a library result with an independent reference.
28. For transformed random variables, explain which assumption controls uncertainty.
29. For transformed random variables, explain which assumption controls economic interpretation.
30. For transformed random variables, identify one condition that would falsify the model.
31. For transformed random variables, state whether the conclusion is conditional or empirical.
32. For transformed random variables, state whether the result is local, asymptotic, or global.
33. For transformed random variables, check whether rescaling changes the reported units.
34. For transformed random variables, check whether annualization uses the declared sampling frequency.
35. For transformed random variables, check whether the sample selection could introduce survivorship.
36. For transformed random variables, check whether the evaluation could leak future labels.
37. For transformed random variables, save the output artifact with a deterministic identifier.
38. For transformed random variables, re-run the calculation from a clean environment.
39. For transformed random variables, compare the clean result with the local result.
40. For transformed random variables, preserve a failure report when a gate rejects the input.
41. For transformed random variables, do not replace a failed assumption with a convenient default.
42. For transformed random variables, use the result to answer the stated question and no broader question.
43. For transformed random variables, write the next competence exercise as a measurable calculation.
