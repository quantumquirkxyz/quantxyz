# Inference, uncertainty, and evaluation

## 1. Estimation versus prediction

An estimator $\widehat\theta$ summarizes a sample. A forecast $\widehat y_{t+h}$ is an action-oriented prediction. Their uncertainties differ:

- parameter uncertainty concerns $\widehat\theta$;
- forecast uncertainty also includes future shock uncertainty;
- economic uncertainty includes costs, liquidity, and regime changes.

Do not present a point estimate as if it were a guaranteed value.

## 2. Fold-level evaluation

For fold (k), compute the metric only on that fold:

$$
\operatorname{MSE}_k=\frac{1}{n_k}\sum_{i\in k}
(y_i-\widehat y_i)^2.
$$

Report the vector ((\operatorname{MSE}_1,\ldots,\operatorname{MSE}_K)), not just a pooled average. Fold dispersion reveals regime sensitivity.

## 3. Bootstrap caution

The iid bootstrap resamples individual observations. For dependent time series, this can destroy serial structure. Alternatives include block bootstrap and stationary bootstrap. The choice must match the dependence assumptions.

A percentile interval is formed by the empirical quantiles of bootstrap estimates:

$$
[Q_{\alpha/2}(\widehat\theta^*),Q_{1-\alpha/2}(\widehat\theta^*)].
$$

Coverage is an empirical property of a simulation under a chosen data-generating process; it is not automatic in real data.

## 4. Multiple testing

If (m) hypotheses are searched, a nominal (p)-value threshold applied repeatedly no longer controls the probability of at least one false discovery. Research logs should record:

- hypotheses attempted;
- features and hyperparameters tested;
- failed experiments;
- selection rule;
- untouched final test set.

The final test set must not become another tuning set.

## 5. Economic evaluation

For a position (w_t) held over (t	o t+1), a simple net return is

$$
R^{\text{net}}_{t+1}=w_tR_{t+1}-c_t,
$$

where (c_t\ge0) includes fees, spread crossing, slippage, funding, and other costs in return units. If (w_t) is dimensionless exposure, (R^{\text{net}}) is dimensionless.

A study should report turnover, drawdown, tail loss, capacity assumptions, and sensitivity to costs. Statistical significance alone does not establish investability.

## Beginner bridge for Inference, uncertainty, and evaluation

The lesson on inference uncertainty and evaluation asks which observable or state variable is being measured.
For inference uncertainty and evaluation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of inference uncertainty and evaluation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for inference uncertainty and evaluation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For inference uncertainty and evaluation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for inference uncertainty and evaluation connected to the research question.

### Numerical bridge

For inference uncertainty and evaluation, use a reference input of 7 units and a perturbed input of 8 units.
The absolute change for inference uncertainty and evaluation is one unit, while the relative change is $1/7=0.1429$.
For inference uncertainty and evaluation, this distinction matters whenever scale or units affect interpretation.

For inference uncertainty and evaluation, the hand calculation is

$$
\Delta x=(8)-7=1.
$$

For inference uncertainty and evaluation, the limiting case is obtained by setting the perturbation to zero.
The expected output for inference uncertainty and evaluation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For inference uncertainty and evaluation, record the sampling frequency and timezone before calculating.
For inference uncertainty and evaluation, record whether observations are synthetic, historical, or live.
For inference uncertainty and evaluation, state whether parameters are known, estimated, or calibrated.
For inference uncertainty and evaluation, state which data were available at the decision timestamp.
For inference uncertainty and evaluation, declare the currency, unit scale, and annualization convention.
For inference uncertainty and evaluation, distinguish a conditional model statement from an empirical claim.
For inference uncertainty and evaluation, write the boundary case that should be true at zero exposure.
For inference uncertainty and evaluation, write the perturbation whose direction has a known interpretation.
For inference uncertainty and evaluation, store the configuration and random seed when randomness is used.
For inference uncertainty and evaluation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for inference uncertainty and evaluation | Failure signal | inference uncertainty and evaluation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | inference uncertainty and evaluation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | inference uncertainty and evaluation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | inference uncertainty and evaluation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | inference uncertainty and evaluation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | inference uncertainty and evaluation |

### Implementation bridge

For inference uncertainty and evaluation, connect the equation to the matching function under `src/quantxyz/`.
For inference uncertainty and evaluation, test one analytical value and one invalid input. For inference uncertainty and evaluation, compare
the library output with an independently written reference, not a copied expression.
For inference uncertainty and evaluation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For inference uncertainty and evaluation, a plausible result can still fail because the sample was revised after
the decision time. For inference uncertainty and evaluation, dependence can invalidate an independent-error
formula. For inference uncertainty and evaluation, omitted fees or constraints can reverse an economic conclusion.
For inference uncertainty and evaluation, a calibrated parameter can fit the sample while failing out of sample.
For inference uncertainty and evaluation, synthetic data can verify a code path but cannot prove a market edge.
For inference uncertainty and evaluation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For inference uncertainty and evaluation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For inference uncertainty and evaluation, recompute the example after increasing the reference input by 10%.
For inference uncertainty and evaluation, explain whether the absolute and relative conclusions agree. For
inference uncertainty and evaluation, add a test for the zero-input boundary and one test for a non-finite value.
For inference uncertainty and evaluation, finish with one sentence describing what this note does not prove.

## Additional worked checks for Inference, uncertainty, and evaluation

For inference uncertainty and evaluation, calculate the output with the reference input and write the unit beside the result.
For inference uncertainty and evaluation, repeat the calculation after increasing the first input by one percent.
For inference uncertainty and evaluation, compare the absolute response with the response measured in relative units.
For inference uncertainty and evaluation, identify the parameter that controls scale and the parameter that controls direction.
For inference uncertainty and evaluation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For inference uncertainty and evaluation, verify that the data timestamp precedes the decision timestamp.
For inference uncertainty and evaluation, test a zero-exposure case and record the expected limiting value.
For inference uncertainty and evaluation, test a negative or invalid input and require an explicit failure.
For inference uncertainty and evaluation, inspect whether rounding changes the sign of the final quantity.
For inference uncertainty and evaluation, preserve the unrounded intermediate value in the notebook output.
For inference uncertainty and evaluation, compare the implementation with a second independently written calculation.
For inference uncertainty and evaluation, report the tolerance before comparing floating-point values.
For inference uncertainty and evaluation, record the random seed only when a random draw is actually used.
For inference uncertainty and evaluation, document the sample frequency and timezone in the experiment metadata.
For inference uncertainty and evaluation, distinguish a model assumption from a fact observed in data.
For inference uncertainty and evaluation, explain which failure mode would make the formula economically misleading.
For inference uncertainty and evaluation, add a sensitivity row for a small positive perturbation.
For inference uncertainty and evaluation, add a sensitivity row for a small negative perturbation.
For inference uncertainty and evaluation, verify that units remain consistent after annualization or rescaling.
For inference uncertainty and evaluation, state whether dependence between observations changes the uncertainty calculation.
For inference uncertainty and evaluation, identify a possible look-ahead path and the timestamp check that blocks it.
For inference uncertainty and evaluation, identify a possible survivorship path and the universe check that blocks it.
For inference uncertainty and evaluation, state what synthetic data can test and what it cannot establish.
For inference uncertainty and evaluation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For inference uncertainty and evaluation, write one unit test for a known analytical value.
For inference uncertainty and evaluation, write one invariant test for a boundary or conservation relationship.
For inference uncertainty and evaluation, write one negative test for malformed input.
For inference uncertainty and evaluation, store the configuration hash beside the output artifact.
For inference uncertainty and evaluation, reproduce the calculation from a clean checkout before interpreting it.
For inference uncertainty and evaluation, finish by stating the evidence threshold required for a stronger claim.
