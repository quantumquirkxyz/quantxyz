# Joint Laws And Covariance

## Objective

This note derives joint laws and covariance from first principles using `a joint mass p_{ij}`.
The identity is mathematical; a financial application requires a separate estimand, dataset, and validation design (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Symbols, units, regularity conditions, and information timing are explicit (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Assumptions

The domain and state space are fixed before calculation (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Inputs are finite and available at the stated information time (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Differentiation and integration require the smoothness and integrability used below (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Statistical conclusions require the independence, distributional, or tail assumptions stated below (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A numerical approximation is local or asymptotic only within its stated regime (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Derivation

1. Start with \(E[X]=Σ_i i p_X(i)\).

2. Start with \(E[XY]=Σ_iΣ_jij p_{ij}\).

3. Start with \(Cov(X,Y)=E[XY]-E[X]E[Y]\).

4. Start with \(Var(aX+bY)=a²VarX+b²VarY+2abCov\).

5. Start with \(|Cov|≤sqrt(VarX VarY)\).

## Interpretation

The first-order term describes local sensitivity or the law's central tendency (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The second-order term records curvature, dispersion, or dependence (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The limiting case is obtained by shrinking the perturbation, increasing sample size, or moving the threshold (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
If the limit or integral fails under the assumptions, the conclusion must be weakened (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Delimited mathematical form

$\text{Central identity: } E[X]=Σ_i i p_X(i)$
The display is the symbolic object being checked; the companion problem supplies concrete substitutions (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Numerical parity

Use the companion problem to substitute exact values into every displayed symbol (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Keep fractions until the final display; decimal rounding is not an algebraic operation (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
The independent calculation must match sign, scale, and units (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A mismatch indicates an algebraic, convention, or implementation error (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Finance connection

The structure can enter pricing, risk, estimation, or allocation only after the estimand is selected (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Prices, returns, probabilities, and variances are distinct objects with distinct units (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Dependence, non-stationarity, impact, revisions, and leakage can invalidate an application (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
A correct identity is not evidence of a live trading edge (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Failure modes

Check boundaries, singular matrices, non-integrable tails, and non-finite values (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check approximation radius, asymptotic regime, and numerical stability (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check that conditioning information precedes the prediction timestamp (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check whether covariance or likelihood uses divisor n or n-1 (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Check solver convergence to the intended branch.

## Reproducibility

Record inputs, units, precision, assumptions, and random seeds (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Recompute symbolically and numerically before interpreting the result (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
An independent implementation should agree without copying rendered output (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Competence check

Derive the central identity without looking at the answer (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).
Perturb one assumption, quantify the change, and name a diagnostic that would detect it (lesson `lectures-02-probability-statistics-2.4-joint-laws-and-covariance-notes-01-joint-laws-and-covariance`).

## Additional worked checks for Joint Laws And Covariance

For joint laws and covariance, calculate the output with the reference input and write the unit beside the result.
For joint laws and covariance, repeat the calculation after increasing the first input by one percent.
For joint laws and covariance, compare the absolute response with the response measured in relative units.
For joint laws and covariance, identify the parameter that controls scale and the parameter that controls direction.
For joint laws and covariance, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For joint laws and covariance, verify that the data timestamp precedes the decision timestamp.
For joint laws and covariance, test a zero-exposure case and record the expected limiting value.
For joint laws and covariance, test a negative or invalid input and require an explicit failure.
For joint laws and covariance, inspect whether rounding changes the sign of the final quantity.
For joint laws and covariance, preserve the unrounded intermediate value in the notebook output.
For joint laws and covariance, compare the implementation with a second independently written calculation.
For joint laws and covariance, report the tolerance before comparing floating-point values.
For joint laws and covariance, record the random seed only when a random draw is actually used.
For joint laws and covariance, document the sample frequency and timezone in the experiment metadata.
For joint laws and covariance, distinguish a model assumption from a fact observed in data.
For joint laws and covariance, explain which failure mode would make the formula economically misleading.
For joint laws and covariance, add a sensitivity row for a small positive perturbation.
For joint laws and covariance, add a sensitivity row for a small negative perturbation.
For joint laws and covariance, verify that units remain consistent after annualization or rescaling.
For joint laws and covariance, state whether dependence between observations changes the uncertainty calculation.
For joint laws and covariance, identify a possible look-ahead path and the timestamp check that blocks it.
For joint laws and covariance, identify a possible survivorship path and the universe check that blocks it.
For joint laws and covariance, state what synthetic data can test and what it cannot establish.
For joint laws and covariance, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For joint laws and covariance, write one unit test for a known analytical value.
For joint laws and covariance, write one invariant test for a boundary or conservation relationship.
For joint laws and covariance, write one negative test for malformed input.
For joint laws and covariance, store the configuration hash beside the output artifact.
For joint laws and covariance, reproduce the calculation from a clean checkout before interpreting it.
For joint laws and covariance, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Joint Laws And Covariance

1. For joint laws and covariance, define the target before looking at any computed output.
2. For joint laws and covariance, write the input vector and preserve its ordering.
3. For joint laws and covariance, record whether each quantity is a level, return, rate, price, or probability.
4. For joint laws and covariance, state the time unit and the endpoint convention.
5. For joint laws and covariance, separate deterministic arithmetic from random sampling.
6. For joint laws and covariance, use a reference value that can be computed by hand.
7. For joint laws and covariance, calculate the numerator before calculating the denominator.
8. For joint laws and covariance, check the denominator is finite and non-zero.
9. For joint laws and covariance, retain sufficient precision for the final comparison.
10. For joint laws and covariance, compare the sign with the economic interpretation.
11. For joint laws and covariance, check the magnitude against a boundary case.
12. For joint laws and covariance, perturb the first input and record the directional response.
13. For joint laws and covariance, perturb the second input and record the directional response.
14. For joint laws and covariance, repeat the calculation with a different representation of the same input.
15. For joint laws and covariance, report the absolute difference from the reference calculation.
16. For joint laws and covariance, report the relative difference when the reference is non-zero.
17. For joint laws and covariance, set the declared tolerance before running the assertion.
18. For joint laws and covariance, reject non-finite values instead of converting them to zero.
19. For joint laws and covariance, reject missing timestamps instead of inferring them from row order.
20. For joint laws and covariance, reject a future information field at the decision boundary.
21. For joint laws and covariance, keep synthetic examples separate from market evidence.
22. For joint laws and covariance, preserve the configuration used to obtain the displayed number.
23. For joint laws and covariance, record the source path of the implementation under test.
24. For joint laws and covariance, add a negative test for an invalid unit or scale.
25. For joint laws and covariance, add a boundary test for zero exposure or zero horizon.
26. For joint laws and covariance, add an invariant test for the mathematical relationship.
27. For joint laws and covariance, compare a library result with an independent reference.
28. For joint laws and covariance, explain which assumption controls uncertainty.
29. For joint laws and covariance, explain which assumption controls economic interpretation.
30. For joint laws and covariance, identify one condition that would falsify the model.
31. For joint laws and covariance, state whether the conclusion is conditional or empirical.
32. For joint laws and covariance, state whether the result is local, asymptotic, or global.
33. For joint laws and covariance, check whether rescaling changes the reported units.
34. For joint laws and covariance, check whether annualization uses the declared sampling frequency.
35. For joint laws and covariance, check whether the sample selection could introduce survivorship.
36. For joint laws and covariance, check whether the evaluation could leak future labels.
37. For joint laws and covariance, save the output artifact with a deterministic identifier.
38. For joint laws and covariance, re-run the calculation from a clean environment.
39. For joint laws and covariance, compare the clean result with the local result.
40. For joint laws and covariance, preserve a failure report when a gate rejects the input.
41. For joint laws and covariance, do not replace a failed assumption with a convenient default.
42. For joint laws and covariance, use the result to answer the stated question and no broader question.
43. For joint laws and covariance, write the next competence exercise as a measurable calculation.
