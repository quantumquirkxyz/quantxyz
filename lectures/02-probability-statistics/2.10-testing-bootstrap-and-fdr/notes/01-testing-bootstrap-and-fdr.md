# Testing And Bootstrap

## Objective

This note derives testing and bootstrap from first principles using \(H₀:μ=0\).
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Derivation

1. Start with \(t=x̄/(s/sqrt(n))\).

2. Start with \(Gaussian H₀ gives Student t\).

3. Start with `bootstrap resamples rows with replacement`.

4. Start with \(p*=P*(T*≥T_obs)\).

5. Start with \(BH rejects p_(i)≤iq/m\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Delimited mathematical form

$\text{Central identity: } t=x̄/(s/sqrt(n))$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.10-testing-bootstrap-and-fdr-notes-01-testing-bootstrap-and-fdr`).

## Additional worked checks for Testing And Bootstrap

For testing and bootstrap, calculate the output with the reference input and write the unit beside the result.
For testing and bootstrap, repeat the calculation after increasing the first input by one percent.
For testing and bootstrap, compare the absolute response with the response measured in relative units.
For testing and bootstrap, identify the parameter that controls scale and the parameter that controls direction.
For testing and bootstrap, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For testing and bootstrap, verify that the data timestamp precedes the decision timestamp.
For testing and bootstrap, test a zero-exposure case and record the expected limiting value.
For testing and bootstrap, test a negative or invalid input and require an explicit failure.
For testing and bootstrap, inspect whether rounding changes the sign of the final quantity.
For testing and bootstrap, preserve the unrounded intermediate value in the notebook output.
For testing and bootstrap, compare the implementation with a second independently written calculation.
For testing and bootstrap, report the tolerance before comparing floating-point values.
For testing and bootstrap, record the random seed only when a random draw is actually used.
For testing and bootstrap, document the sample frequency and timezone in the experiment metadata.
For testing and bootstrap, distinguish a model assumption from a fact observed in data.
For testing and bootstrap, explain which failure mode would make the formula economically misleading.
For testing and bootstrap, add a sensitivity row for a small positive perturbation.
For testing and bootstrap, add a sensitivity row for a small negative perturbation.
For testing and bootstrap, verify that units remain consistent after annualization or rescaling.
For testing and bootstrap, state whether dependence between observations changes the uncertainty calculation.
For testing and bootstrap, identify a possible look-ahead path and the timestamp check that blocks it.
For testing and bootstrap, identify a possible survivorship path and the universe check that blocks it.
For testing and bootstrap, state what synthetic data can test and what it cannot establish.
For testing and bootstrap, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For testing and bootstrap, write one unit test for a known analytical value.
For testing and bootstrap, write one invariant test for a boundary or conservation relationship.
For testing and bootstrap, write one negative test for malformed input.
For testing and bootstrap, store the configuration hash beside the output artifact.
For testing and bootstrap, reproduce the calculation from a clean checkout before interpreting it.
For testing and bootstrap, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Testing And Bootstrap

1. For testing and bootstrap, define the target before looking at any computed output.
2. For testing and bootstrap, write the input vector and preserve its ordering.
3. For testing and bootstrap, record whether each quantity is a level, return, rate, price, or probability.
4. For testing and bootstrap, state the time unit and the endpoint convention.
5. For testing and bootstrap, separate deterministic arithmetic from random sampling.
6. For testing and bootstrap, use a reference value that can be computed by hand.
7. For testing and bootstrap, calculate the numerator before calculating the denominator.
8. For testing and bootstrap, check the denominator is finite and non-zero.
9. For testing and bootstrap, retain sufficient precision for the final comparison.
10. For testing and bootstrap, compare the sign with the economic interpretation.
11. For testing and bootstrap, check the magnitude against a boundary case.
12. For testing and bootstrap, perturb the first input and record the directional response.
13. For testing and bootstrap, perturb the second input and record the directional response.
14. For testing and bootstrap, repeat the calculation with a different representation of the same input.
15. For testing and bootstrap, report the absolute difference from the reference calculation.
16. For testing and bootstrap, report the relative difference when the reference is non-zero.
17. For testing and bootstrap, set the declared tolerance before running the assertion.
18. For testing and bootstrap, reject non-finite values instead of converting them to zero.
19. For testing and bootstrap, reject missing timestamps instead of inferring them from row order.
20. For testing and bootstrap, reject a future information field at the decision boundary.
21. For testing and bootstrap, keep synthetic examples separate from market evidence.
22. For testing and bootstrap, preserve the configuration used to obtain the displayed number.
23. For testing and bootstrap, record the source path of the implementation under test.
24. For testing and bootstrap, add a negative test for an invalid unit or scale.
25. For testing and bootstrap, add a boundary test for zero exposure or zero horizon.
26. For testing and bootstrap, add an invariant test for the mathematical relationship.
27. For testing and bootstrap, compare a library result with an independent reference.
28. For testing and bootstrap, explain which assumption controls uncertainty.
29. For testing and bootstrap, explain which assumption controls economic interpretation.
30. For testing and bootstrap, identify one condition that would falsify the model.
31. For testing and bootstrap, state whether the conclusion is conditional or empirical.
32. For testing and bootstrap, state whether the result is local, asymptotic, or global.
33. For testing and bootstrap, check whether rescaling changes the reported units.
34. For testing and bootstrap, check whether annualization uses the declared sampling frequency.
35. For testing and bootstrap, check whether the sample selection could introduce survivorship.
36. For testing and bootstrap, check whether the evaluation could leak future labels.
37. For testing and bootstrap, save the output artifact with a deterministic identifier.
38. For testing and bootstrap, re-run the calculation from a clean environment.
39. For testing and bootstrap, compare the clean result with the local result.
40. For testing and bootstrap, preserve a failure report when a gate rejects the input.
41. For testing and bootstrap, do not replace a failed assumption with a convenient default.
42. For testing and bootstrap, use the result to answer the stated question and no broader question.
43. For testing and bootstrap, write the next competence exercise as a measurable calculation.
