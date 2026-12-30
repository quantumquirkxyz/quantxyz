# Eigenvalues, Svd, And Pca

## Objective

This note derives eigenvalues, SVD, and PCA from first principles using `X=diag(2,1)`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Inputs are finite and available at the stated information time (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Derivation

1. Start with `XᵀX=diag(4,1)`.

2. Start with `σ₁=2, σ₂=1`.

3. Start with `v₁=(1,0), v₂=(0,1)`.

4. Start with `λ₁=4/3 for XᵀX/3`.

5. Start with `X₁=σ₁u₁v₁ᵀ`.

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Delimited mathematical form

$$\text{Central identity: } XᵀX=diag(4,1)$$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
The independent calculation must match sign, scale, and units (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
A correct identity is not evidence of a live trading edge (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
An independent implementation should agree without copying rendered output (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-01-mathematical-foundations-1.6-eigenvalues-svd-and-pca-notes-01-eigenvalues-svd-and-pca`).

## Additional worked checks for Eigenvalues, Svd, And Pca

For eigenvalues svd and pca, calculate the output with the reference input and write the unit beside the result.
For eigenvalues svd and pca, repeat the calculation after increasing the first input by one percent.
For eigenvalues svd and pca, compare the absolute response with the response measured in relative units.
For eigenvalues svd and pca, identify the parameter that controls scale and the parameter that controls direction.
For eigenvalues svd and pca, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For eigenvalues svd and pca, verify that the data timestamp precedes the decision timestamp.
For eigenvalues svd and pca, test a zero-exposure case and record the expected limiting value.
For eigenvalues svd and pca, test a negative or invalid input and require an explicit failure.
For eigenvalues svd and pca, inspect whether rounding changes the sign of the final quantity.
For eigenvalues svd and pca, preserve the unrounded intermediate value in the notebook output.
For eigenvalues svd and pca, compare the implementation with a second independently written calculation.
For eigenvalues svd and pca, report the tolerance before comparing floating-point values.
For eigenvalues svd and pca, record the random seed only when a random draw is actually used.
For eigenvalues svd and pca, document the sample frequency and timezone in the experiment metadata.
For eigenvalues svd and pca, distinguish a model assumption from a fact observed in data.
For eigenvalues svd and pca, explain which failure mode would make the formula economically misleading.
For eigenvalues svd and pca, add a sensitivity row for a small positive perturbation.
For eigenvalues svd and pca, add a sensitivity row for a small negative perturbation.
For eigenvalues svd and pca, verify that units remain consistent after annualization or rescaling.
For eigenvalues svd and pca, state whether dependence between observations changes the uncertainty calculation.
For eigenvalues svd and pca, identify a possible look-ahead path and the timestamp check that blocks it.
For eigenvalues svd and pca, identify a possible survivorship path and the universe check that blocks it.
For eigenvalues svd and pca, state what synthetic data can test and what it cannot establish.
For eigenvalues svd and pca, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For eigenvalues svd and pca, write one unit test for a known analytical value.
For eigenvalues svd and pca, write one invariant test for a boundary or conservation relationship.
For eigenvalues svd and pca, write one negative test for malformed input.
For eigenvalues svd and pca, store the configuration hash beside the output artifact.
For eigenvalues svd and pca, reproduce the calculation from a clean checkout before interpreting it.
For eigenvalues svd and pca, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Eigenvalues, Svd, And Pca

1. For eigenvalues svd and pca, define the target before looking at any computed output.
2. For eigenvalues svd and pca, write the input vector and preserve its ordering.
3. For eigenvalues svd and pca, record whether each quantity is a level, return, rate, price, or probability.
4. For eigenvalues svd and pca, state the time unit and the endpoint convention.
5. For eigenvalues svd and pca, separate deterministic arithmetic from random sampling.
6. For eigenvalues svd and pca, use a reference value that can be computed by hand.
7. For eigenvalues svd and pca, calculate the numerator before calculating the denominator.
8. For eigenvalues svd and pca, check the denominator is finite and non-zero.
9. For eigenvalues svd and pca, retain sufficient precision for the final comparison.
10. For eigenvalues svd and pca, compare the sign with the economic interpretation.
11. For eigenvalues svd and pca, check the magnitude against a boundary case.
12. For eigenvalues svd and pca, perturb the first input and record the directional response.
13. For eigenvalues svd and pca, perturb the second input and record the directional response.
14. For eigenvalues svd and pca, repeat the calculation with a different representation of the same input.
15. For eigenvalues svd and pca, report the absolute difference from the reference calculation.
16. For eigenvalues svd and pca, report the relative difference when the reference is non-zero.
17. For eigenvalues svd and pca, set the declared tolerance before running the assertion.
18. For eigenvalues svd and pca, reject non-finite values instead of converting them to zero.
19. For eigenvalues svd and pca, reject missing timestamps instead of inferring them from row order.
20. For eigenvalues svd and pca, reject a future information field at the decision boundary.
21. For eigenvalues svd and pca, keep synthetic examples separate from market evidence.
22. For eigenvalues svd and pca, preserve the configuration used to obtain the displayed number.
23. For eigenvalues svd and pca, record the source path of the implementation under test.
24. For eigenvalues svd and pca, add a negative test for an invalid unit or scale.
25. For eigenvalues svd and pca, add a boundary test for zero exposure or zero horizon.
26. For eigenvalues svd and pca, add an invariant test for the mathematical relationship.
27. For eigenvalues svd and pca, compare a library result with an independent reference.
28. For eigenvalues svd and pca, explain which assumption controls uncertainty.
29. For eigenvalues svd and pca, explain which assumption controls economic interpretation.
30. For eigenvalues svd and pca, identify one condition that would falsify the model.
31. For eigenvalues svd and pca, state whether the conclusion is conditional or empirical.
32. For eigenvalues svd and pca, state whether the result is local, asymptotic, or global.
33. For eigenvalues svd and pca, check whether rescaling changes the reported units.
34. For eigenvalues svd and pca, check whether annualization uses the declared sampling frequency.
35. For eigenvalues svd and pca, check whether the sample selection could introduce survivorship.
36. For eigenvalues svd and pca, check whether the evaluation could leak future labels.
37. For eigenvalues svd and pca, save the output artifact with a deterministic identifier.
38. For eigenvalues svd and pca, re-run the calculation from a clean environment.
39. For eigenvalues svd and pca, compare the clean result with the local result.
40. For eigenvalues svd and pca, preserve a failure report when a gate rejects the input.
41. For eigenvalues svd and pca, do not replace a failed assumption with a convenient default.
42. For eigenvalues svd and pca, use the result to answer the stated question and no broader question.
43. For eigenvalues svd and pca, write the next competence exercise as a measurable calculation.
