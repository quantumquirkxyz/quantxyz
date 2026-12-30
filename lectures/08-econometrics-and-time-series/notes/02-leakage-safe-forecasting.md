# Leakage-safe forecasting

## Assumptions

Observations are ordered in time, features available at time $t$ exclude future
observations, and evaluation is chronological. Synthetic data demonstrate the
information boundary rather than estimate a live trading edge.

## 1. The information boundary

For each sample, store:

- (	exttt{feature_time}): latest timestamp permitted for feature construction;
- (	exttt{target_time}): timestamp at which the target becomes observable;
- (	exttt{prediction_time}): when the forecast is generated.

A valid causal sample must satisfy

$$
\texttt{feature\_time}\leq\texttt{prediction\_time}<\texttt{target\_time}.
$$

If a rolling statistic includes the current or future target observation, it is not a valid predictor for that target.

## 2. Example: lagged moving average

For prices (P_t), define the feature using the previous (k) prices:

$$
X_t=\frac{1}{k}\sum_{j=1}^{k}P_{t-j}.
$$

For (k=3),

$$
X_t=\frac{P_{t-1}+P_{t-2}+P_{t-3}}{3}.
$$

The current price (P_t) is intentionally excluded when the research question defines the decision as occurring before (P_t) is incorporated.

## 3. Why shuffled cross-validation fails

Suppose observations are temporally dependent. A random shuffle can place samples from the same regime, event, or overlapping label window in both training and test sets. The model then receives information that would not have been available in chronological deployment.

Use chronological splits:

$$
\mathcal{D}_{\text{train}}(k)=\{1,\ldots,t_k\},\qquad
\mathcal{D}_{\text{test}}(k)=\{t_k+1,\ldots,t_{k+1}\}.
$$

For overlapping labels, add a gap or embargo. The gap removes observations close to the test boundary; the embargo prevents training observations whose information window overlaps the test interval.

## 4. Metric calculations

For errors (e_i=y_i-\widehat y_i), with (n) test observations:

$$
\operatorname{MSE}=\frac1n\sum_{i=1}^{n}e_i^2,
\qquad
\operatorname{RMSE}=\sqrt{\operatorname{MSE}},
\qquad
\operatorname{MAE}=\frac1n\sum_{i=1}^{n}|e_i|.
$$

If (y_i) is a return, these metrics are in return units or squared-return units. Directional accuracy is

$$
\frac1n\sum_{i=1}^{n}\mathbf{1}
\{\operatorname{sign}(y_i)=\operatorname{sign}(\widehat y_i)\}.
$$

It is not a substitute for economic evaluation because it ignores magnitude, turnover, costs, and risk.

## 5. Baseline discipline

At minimum compare:

1. zero-return forecast;
2. last-value or rolling-mean forecast;
3. linear model;
4. regularized linear model.

A complex model that cannot beat a simple baseline after costs has not demonstrated useful incremental information.

## Exercise

Create an artificial leakage by using a centered rolling mean, then replace it with a backward-looking rolling mean. Explain exactly which future observations entered the leaked feature.

## Beginner bridge for Leakage-safe forecasting

The lesson on leakage safe forecasting asks which observable or state variable is being measured.
For leakage safe forecasting, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of leakage safe forecasting should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for leakage safe forecasting] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For leakage safe forecasting, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for leakage safe forecasting connected to the research question.

### Numerical bridge

For leakage safe forecasting, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for leakage safe forecasting is one unit, while the relative change is $1/10=0.1000$.
For leakage safe forecasting, this distinction matters whenever scale or units affect interpretation.

For leakage safe forecasting, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For leakage safe forecasting, the limiting case is obtained by setting the perturbation to zero.
The expected output for leakage safe forecasting is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For leakage safe forecasting, record the sampling frequency and timezone before calculating.
For leakage safe forecasting, record whether observations are synthetic, historical, or live.
For leakage safe forecasting, state whether parameters are known, estimated, or calibrated.
For leakage safe forecasting, state which data were available at the decision timestamp.
For leakage safe forecasting, declare the currency, unit scale, and annualization convention.
For leakage safe forecasting, distinguish a conditional model statement from an empirical claim.
For leakage safe forecasting, write the boundary case that should be true at zero exposure.
For leakage safe forecasting, write the perturbation whose direction has a known interpretation.
For leakage safe forecasting, store the configuration and random seed when randomness is used.
For leakage safe forecasting, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for leakage safe forecasting | Failure signal | leakage safe forecasting |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | leakage safe forecasting |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | leakage safe forecasting |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | leakage safe forecasting |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | leakage safe forecasting |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | leakage safe forecasting |

### Implementation bridge

For leakage safe forecasting, connect the equation to the matching function under `src/quantxyz/`.
For leakage safe forecasting, test one analytical value and one invalid input. For leakage safe forecasting, compare
the library output with an independently written reference, not a copied expression.
For leakage safe forecasting, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For leakage safe forecasting, a plausible result can still fail because the sample was revised after
the decision time. For leakage safe forecasting, dependence can invalidate an independent-error
formula. For leakage safe forecasting, omitted fees or constraints can reverse an economic conclusion.
For leakage safe forecasting, a calibrated parameter can fit the sample while failing out of sample.
For leakage safe forecasting, synthetic data can verify a code path but cannot prove a market edge.
For leakage safe forecasting, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For leakage safe forecasting, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For leakage safe forecasting, recompute the example after increasing the reference input by 10%.
For leakage safe forecasting, explain whether the absolute and relative conclusions agree. For
leakage safe forecasting, add a test for the zero-input boundary and one test for a non-finite value.
For leakage safe forecasting, finish with one sentence describing what this note does not prove.

## Additional worked checks for Leakage-safe forecasting

For leakage safe forecasting, calculate the output with the reference input and write the unit beside the result.
For leakage safe forecasting, repeat the calculation after increasing the first input by one percent.
For leakage safe forecasting, compare the absolute response with the response measured in relative units.
For leakage safe forecasting, identify the parameter that controls scale and the parameter that controls direction.
For leakage safe forecasting, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For leakage safe forecasting, verify that the data timestamp precedes the decision timestamp.
For leakage safe forecasting, test a zero-exposure case and record the expected limiting value.
For leakage safe forecasting, test a negative or invalid input and require an explicit failure.
For leakage safe forecasting, inspect whether rounding changes the sign of the final quantity.
For leakage safe forecasting, preserve the unrounded intermediate value in the notebook output.
For leakage safe forecasting, compare the implementation with a second independently written calculation.
For leakage safe forecasting, report the tolerance before comparing floating-point values.
For leakage safe forecasting, record the random seed only when a random draw is actually used.
For leakage safe forecasting, document the sample frequency and timezone in the experiment metadata.
For leakage safe forecasting, distinguish a model assumption from a fact observed in data.
For leakage safe forecasting, explain which failure mode would make the formula economically misleading.
For leakage safe forecasting, add a sensitivity row for a small positive perturbation.
For leakage safe forecasting, add a sensitivity row for a small negative perturbation.
For leakage safe forecasting, verify that units remain consistent after annualization or rescaling.
For leakage safe forecasting, state whether dependence between observations changes the uncertainty calculation.
For leakage safe forecasting, identify a possible look-ahead path and the timestamp check that blocks it.
For leakage safe forecasting, identify a possible survivorship path and the universe check that blocks it.
For leakage safe forecasting, state what synthetic data can test and what it cannot establish.
For leakage safe forecasting, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For leakage safe forecasting, write one unit test for a known analytical value.
For leakage safe forecasting, write one invariant test for a boundary or conservation relationship.
For leakage safe forecasting, write one negative test for malformed input.
For leakage safe forecasting, store the configuration hash beside the output artifact.
For leakage safe forecasting, reproduce the calculation from a clean checkout before interpreting it.
For leakage safe forecasting, finish by stating the evidence threshold required for a stronger claim.
