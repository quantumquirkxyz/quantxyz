# Data-generating processes and financial targets

## 1. Observable, filtration, and target

Let (P_t>0) be the observed price at discrete time (t), measured in currency units per asset. The one-period log return is

$$
r_{t+1} = \log(P_{t+1})-\log(P_t)
       = \log\left(\frac{P_{t+1}}{P_t}\right).
$$

The target (r_{t+1}) is known only after time (t+1). If a decision is made immediately after observing (P_t), a valid feature (X_t) must be available at time (t). Formally, (X_t) must be measurable with respect to the information set (mathcal{F}_t).

A simple forecasting model is

$$
\widehat r_{t+1}=\beta_0+\beta_1X_t+\varepsilon_{t+1},
\qquad
\mathbb{E}[\varepsilon_{t+1}\mid X_t]=0.
$$

This is a modelling assumption, not a theorem about markets.

## 2. Units and transformations

- (P_t): currency/asset.
- (P_{t+1}/P_t): dimensionless gross return.
- (r_{t+1}): dimensionless log return, often reported in basis points after multiplying by (10^4).
- Volatility: dimensionless standard deviation per sampling interval.

For a simple return (R_{t+1}=P_{t+1}/P_t-1), the exact relation is

$$
r_{t+1}=\log(1+R_{t+1}).
$$

For small (R), (\log(1+R)\approx R), but this approximation should not replace the exact definition in code.

## 3. A fully explicit synthetic example

Suppose (P_t=100) and (P_{t+1}=101) currency units per asset.

1. Gross return:
   [
   G=101/100=1.01.
   ]
2. Simple return:
   [
   R=G-1=0.01=1\%.
   ]
3. Log return:
   [
   r=\log(1.01)\approx0.00995033.
   ]
4. Basis points:
   [
   10^4r\approx99.5033\text{ bp}.
   ]

The units and transformation must be recorded in the data manifest.

## 4. Dependence

A weakly stationary process has constant first and second moments under time translation. Financial returns may have weak linear autocorrelation while their squared returns show persistence. Therefore, independence assumptions must be checked rather than inferred from a visually noisy price chart.

Useful diagnostics include:

- sample autocorrelation and partial autocorrelation;
- rolling mean and variance;
- Ljung–Box tests;
- unit-root tests applied to the correct object;
- stability of residuals across time.

A test result is evidence under assumptions, not proof of stationarity.

## Exercise

Construct (r_{t+1}) from five prices by hand. Then explain which prices are available at time (t=3), and why (P_5) cannot be used in a feature for a decision at (t=3).

## Beginner bridge for Data-generating processes and financial targets

The lesson on data generating processes and financial targets asks which observable or state variable is being measured.
For data generating processes and financial targets, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of data generating processes and financial targets should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for data generating processes and financial targets] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For data generating processes and financial targets, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for data generating processes and financial targets connected to the research question.

### Numerical bridge

For data generating processes and financial targets, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for data generating processes and financial targets is one unit, while the relative change is $1/9=0.1111$.
For data generating processes and financial targets, this distinction matters whenever scale or units affect interpretation.

For data generating processes and financial targets, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For data generating processes and financial targets, the limiting case is obtained by setting the perturbation to zero.
The expected output for data generating processes and financial targets is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For data generating processes and financial targets, record the sampling frequency and timezone before calculating.
For data generating processes and financial targets, record whether observations are synthetic, historical, or live.
For data generating processes and financial targets, state whether parameters are known, estimated, or calibrated.
For data generating processes and financial targets, state which data were available at the decision timestamp.
For data generating processes and financial targets, declare the currency, unit scale, and annualization convention.
For data generating processes and financial targets, distinguish a conditional model statement from an empirical claim.
For data generating processes and financial targets, write the boundary case that should be true at zero exposure.
For data generating processes and financial targets, write the perturbation whose direction has a known interpretation.
For data generating processes and financial targets, store the configuration and random seed when randomness is used.
For data generating processes and financial targets, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for data generating processes and financial targets | Failure signal | data generating processes and financial targets |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | data generating processes and financial targets |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | data generating processes and financial targets |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | data generating processes and financial targets |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | data generating processes and financial targets |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | data generating processes and financial targets |

### Implementation bridge

For data generating processes and financial targets, connect the equation to the matching function under `src/quantxyz/`.
For data generating processes and financial targets, test one analytical value and one invalid input. For data generating processes and financial targets, compare
the library output with an independently written reference, not a copied expression.
For data generating processes and financial targets, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For data generating processes and financial targets, a plausible result can still fail because the sample was revised after
the decision time. For data generating processes and financial targets, dependence can invalidate an independent-error
formula. For data generating processes and financial targets, omitted fees or constraints can reverse an economic conclusion.
For data generating processes and financial targets, a calibrated parameter can fit the sample while failing out of sample.
For data generating processes and financial targets, synthetic data can verify a code path but cannot prove a market edge.
For data generating processes and financial targets, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For data generating processes and financial targets, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For data generating processes and financial targets, recompute the example after increasing the reference input by 10%.
For data generating processes and financial targets, explain whether the absolute and relative conclusions agree. For
data generating processes and financial targets, add a test for the zero-input boundary and one test for a non-finite value.
For data generating processes and financial targets, finish with one sentence describing what this note does not prove.

## Additional worked checks for Data-generating processes and financial targets

For data generating processes and financial targets, calculate the output with the reference input and write the unit beside the result.
For data generating processes and financial targets, repeat the calculation after increasing the first input by one percent.
For data generating processes and financial targets, compare the absolute response with the response measured in relative units.
For data generating processes and financial targets, identify the parameter that controls scale and the parameter that controls direction.
For data generating processes and financial targets, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For data generating processes and financial targets, verify that the data timestamp precedes the decision timestamp.
For data generating processes and financial targets, test a zero-exposure case and record the expected limiting value.
For data generating processes and financial targets, test a negative or invalid input and require an explicit failure.
For data generating processes and financial targets, inspect whether rounding changes the sign of the final quantity.
For data generating processes and financial targets, preserve the unrounded intermediate value in the notebook output.
For data generating processes and financial targets, compare the implementation with a second independently written calculation.
For data generating processes and financial targets, report the tolerance before comparing floating-point values.
For data generating processes and financial targets, record the random seed only when a random draw is actually used.
For data generating processes and financial targets, document the sample frequency and timezone in the experiment metadata.
For data generating processes and financial targets, distinguish a model assumption from a fact observed in data.
For data generating processes and financial targets, explain which failure mode would make the formula economically misleading.
For data generating processes and financial targets, add a sensitivity row for a small positive perturbation.
For data generating processes and financial targets, add a sensitivity row for a small negative perturbation.
For data generating processes and financial targets, verify that units remain consistent after annualization or rescaling.
For data generating processes and financial targets, state whether dependence between observations changes the uncertainty calculation.
For data generating processes and financial targets, identify a possible look-ahead path and the timestamp check that blocks it.
For data generating processes and financial targets, identify a possible survivorship path and the universe check that blocks it.
For data generating processes and financial targets, state what synthetic data can test and what it cannot establish.
For data generating processes and financial targets, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For data generating processes and financial targets, write one unit test for a known analytical value.
For data generating processes and financial targets, write one invariant test for a boundary or conservation relationship.
For data generating processes and financial targets, write one negative test for malformed input.
For data generating processes and financial targets, store the configuration hash beside the output artifact.
For data generating processes and financial targets, reproduce the calculation from a clean checkout before interpreting it.
For data generating processes and financial targets, finish by stating the evidence threshold required for a stronger claim.
