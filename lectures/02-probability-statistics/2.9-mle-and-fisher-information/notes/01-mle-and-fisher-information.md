# Gaussian Mle

## Objective

This note derives Gaussian MLE from first principles using \(X_i~N(μ,σ²)\).
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Derivation

1. Start with \(ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)\).

2. Start with \(∂_μℓ=Σ(x_i-μ)/σ²\).

3. Start with \(μ̂=x̄\).

4. Start with \(σ̂²=n⁻¹Σ(x_i-x̄)²\).

5. Start with \(I_μ=n/σ²\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Delimited mathematical form

$\text{Central identity: } ℓ=-n/2log(2πσ²)-Σ(x_i-μ)²/(2σ²)$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.9-mle-and-fisher-information-notes-01-mle-and-fisher-information`).

## Additional worked checks for Gaussian Mle

For gaussian mle, calculate the output with the reference input and write the unit beside the result.
For gaussian mle, repeat the calculation after increasing the first input by one percent.
For gaussian mle, compare the absolute response with the response measured in relative units.
For gaussian mle, identify the parameter that controls scale and the parameter that controls direction.
For gaussian mle, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For gaussian mle, verify that the data timestamp precedes the decision timestamp.
For gaussian mle, test a zero-exposure case and record the expected limiting value.
For gaussian mle, test a negative or invalid input and require an explicit failure.
For gaussian mle, inspect whether rounding changes the sign of the final quantity.
For gaussian mle, preserve the unrounded intermediate value in the notebook output.
For gaussian mle, compare the implementation with a second independently written calculation.
For gaussian mle, report the tolerance before comparing floating-point values.
For gaussian mle, record the random seed only when a random draw is actually used.
For gaussian mle, document the sample frequency and timezone in the experiment metadata.
For gaussian mle, distinguish a model assumption from a fact observed in data.
For gaussian mle, explain which failure mode would make the formula economically misleading.
For gaussian mle, add a sensitivity row for a small positive perturbation.
For gaussian mle, add a sensitivity row for a small negative perturbation.
For gaussian mle, verify that units remain consistent after annualization or rescaling.
For gaussian mle, state whether dependence between observations changes the uncertainty calculation.
For gaussian mle, identify a possible look-ahead path and the timestamp check that blocks it.
For gaussian mle, identify a possible survivorship path and the universe check that blocks it.
For gaussian mle, state what synthetic data can test and what it cannot establish.
For gaussian mle, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For gaussian mle, write one unit test for a known analytical value.
For gaussian mle, write one invariant test for a boundary or conservation relationship.
For gaussian mle, write one negative test for malformed input.
For gaussian mle, store the configuration hash beside the output artifact.
For gaussian mle, reproduce the calculation from a clean checkout before interpreting it.
For gaussian mle, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Gaussian Mle

1. For gaussian mle, define the target before looking at any computed output.
2. For gaussian mle, write the input vector and preserve its ordering.
3. For gaussian mle, record whether each quantity is a level, return, rate, price, or probability.
4. For gaussian mle, state the time unit and the endpoint convention.
5. For gaussian mle, separate deterministic arithmetic from random sampling.
6. For gaussian mle, use a reference value that can be computed by hand.
7. For gaussian mle, calculate the numerator before calculating the denominator.
8. For gaussian mle, check the denominator is finite and non-zero.
9. For gaussian mle, retain sufficient precision for the final comparison.
10. For gaussian mle, compare the sign with the economic interpretation.
11. For gaussian mle, check the magnitude against a boundary case.
12. For gaussian mle, perturb the first input and record the directional response.
13. For gaussian mle, perturb the second input and record the directional response.
14. For gaussian mle, repeat the calculation with a different representation of the same input.
15. For gaussian mle, report the absolute difference from the reference calculation.
16. For gaussian mle, report the relative difference when the reference is non-zero.
17. For gaussian mle, set the declared tolerance before running the assertion.
18. For gaussian mle, reject non-finite values instead of converting them to zero.
19. For gaussian mle, reject missing timestamps instead of inferring them from row order.
20. For gaussian mle, reject a future information field at the decision boundary.
21. For gaussian mle, keep synthetic examples separate from market evidence.
22. For gaussian mle, preserve the configuration used to obtain the displayed number.
23. For gaussian mle, record the source path of the implementation under test.
24. For gaussian mle, add a negative test for an invalid unit or scale.
25. For gaussian mle, add a boundary test for zero exposure or zero horizon.
26. For gaussian mle, add an invariant test for the mathematical relationship.
27. For gaussian mle, compare a library result with an independent reference.
28. For gaussian mle, explain which assumption controls uncertainty.
29. For gaussian mle, explain which assumption controls economic interpretation.
30. For gaussian mle, identify one condition that would falsify the model.
31. For gaussian mle, state whether the conclusion is conditional or empirical.
32. For gaussian mle, state whether the result is local, asymptotic, or global.
33. For gaussian mle, check whether rescaling changes the reported units.
34. For gaussian mle, check whether annualization uses the declared sampling frequency.
35. For gaussian mle, check whether the sample selection could introduce survivorship.
36. For gaussian mle, check whether the evaluation could leak future labels.
37. For gaussian mle, save the output artifact with a deterministic identifier.
38. For gaussian mle, re-run the calculation from a clean environment.
39. For gaussian mle, compare the clean result with the local result.
40. For gaussian mle, preserve a failure report when a gate rejects the input.
41. For gaussian mle, do not replace a failed assumption with a convenient default.
42. For gaussian mle, use the result to answer the stated question and no broader question.
43. For gaussian mle, write the next competence exercise as a measurable calculation.
