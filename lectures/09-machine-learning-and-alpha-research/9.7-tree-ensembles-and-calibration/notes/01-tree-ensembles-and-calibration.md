# 9.7 Tree Ensembles and Calibration

## Intuition

Tree ensembles approximate nonlinear decision rules by averaging many weak or unstable rules. Calibration asks whether predicted probabilities correspond to observed frequencies; discrimination and calibration are different properties.

## Brier score derivation

For forecasts $p=(0.8,0.2)$ and outcomes $y=(1,0)$, the Brier score is

$$
B=\frac{1}{2}[(0.8-1)^2+(0.2-0)^2]
=\frac{1}{2}[(-0.2)^2+(0.2)^2]
=\frac{0.04+0.04}{2}=0.04.
$$

Lower is better, but the score is only comparable when the outcome definition and sample are identical.

## Ensembles

A random forest averages decorrelated tree predictions. Gradient boosting adds trees sequentially to reduce a loss:

$$
F_m(x)=F_{m-1}(x)+\eta h_m(x),
$$

where $\eta$ is the learning rate. Increasing depth or the number of boosting rounds can lower training error while worsening future error, so all tuning belongs inside the training period.

## Reliability and calibration

Partition predictions into bins $b$. Expected calibration error is

$$
ECE=\sum_b\frac{n_b}{n}
\left|\overline p_b-\overline y_b\right|.
$$

For predictions $0.8,0.2$ in separate bins with outcomes $1,0$, each bin has zero gap and $ECE=0$, even though the Brier score is not zero. This illustrates why calibration and accuracy must be reported together.

## Python parity check

~~~python
from quantxyz.ml.regularization import brier_score

assert brier_score([0.8, 0.2], [1.0, 0.0]) == 0.04
~~~

## Limits

Class imbalance, changing base rates, and temporal dependence can make random calibration splits misleading. Use chronological or purged folds and report uncertainty around calibration metrics.

## Competence check

Compute the Brier score for predictions $0.6,0.4$ with outcomes $1,0$, then compare it with 0.04.

## Beginner bridge for 9.7 Tree Ensembles and Calibration

The lesson on 9 7 tree ensembles and calibration asks which observable or state variable is being measured.
For 9 7 tree ensembles and calibration, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 7 tree ensembles and calibration should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 7 tree ensembles and calibration] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 7 tree ensembles and calibration, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 7 tree ensembles and calibration connected to the research question.

### Numerical bridge

For 9 7 tree ensembles and calibration, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for 9 7 tree ensembles and calibration is one unit, while the relative change is $1/8=0.1250$.
For 9 7 tree ensembles and calibration, this distinction matters whenever scale or units affect interpretation.

For 9 7 tree ensembles and calibration, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For 9 7 tree ensembles and calibration, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 7 tree ensembles and calibration is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 7 tree ensembles and calibration, record the sampling frequency and timezone before calculating.
For 9 7 tree ensembles and calibration, record whether observations are synthetic, historical, or live.
For 9 7 tree ensembles and calibration, state whether parameters are known, estimated, or calibrated.
For 9 7 tree ensembles and calibration, state which data were available at the decision timestamp.
For 9 7 tree ensembles and calibration, declare the currency, unit scale, and annualization convention.
For 9 7 tree ensembles and calibration, distinguish a conditional model statement from an empirical claim.
For 9 7 tree ensembles and calibration, write the boundary case that should be true at zero exposure.
For 9 7 tree ensembles and calibration, write the perturbation whose direction has a known interpretation.
For 9 7 tree ensembles and calibration, store the configuration and random seed when randomness is used.
For 9 7 tree ensembles and calibration, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 7 tree ensembles and calibration | Failure signal | 9 7 tree ensembles and calibration |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 7 tree ensembles and calibration |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 7 tree ensembles and calibration |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 7 tree ensembles and calibration |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 7 tree ensembles and calibration |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 7 tree ensembles and calibration |

### Implementation bridge

For 9 7 tree ensembles and calibration, connect the equation to the matching function under `src/quantxyz/`.
For 9 7 tree ensembles and calibration, test one analytical value and one invalid input. For 9 7 tree ensembles and calibration, compare
the library output with an independently written reference, not a copied expression.
For 9 7 tree ensembles and calibration, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 7 tree ensembles and calibration, a plausible result can still fail because the sample was revised after
the decision time. For 9 7 tree ensembles and calibration, dependence can invalidate an independent-error
formula. For 9 7 tree ensembles and calibration, omitted fees or constraints can reverse an economic conclusion.
For 9 7 tree ensembles and calibration, a calibrated parameter can fit the sample while failing out of sample.
For 9 7 tree ensembles and calibration, synthetic data can verify a code path but cannot prove a market edge.
For 9 7 tree ensembles and calibration, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 7 tree ensembles and calibration, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 7 tree ensembles and calibration, recompute the example after increasing the reference input by 10%.
For 9 7 tree ensembles and calibration, explain whether the absolute and relative conclusions agree. For
9 7 tree ensembles and calibration, add a test for the zero-input boundary and one test for a non-finite value.
For 9 7 tree ensembles and calibration, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.7 Tree Ensembles and Calibration

For 9 7 tree ensembles and calibration, calculate the output with the reference input and write the unit beside the result.
For 9 7 tree ensembles and calibration, repeat the calculation after increasing the first input by one percent.
For 9 7 tree ensembles and calibration, compare the absolute response with the response measured in relative units.
For 9 7 tree ensembles and calibration, identify the parameter that controls scale and the parameter that controls direction.
For 9 7 tree ensembles and calibration, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 7 tree ensembles and calibration, verify that the data timestamp precedes the decision timestamp.
For 9 7 tree ensembles and calibration, test a zero-exposure case and record the expected limiting value.
For 9 7 tree ensembles and calibration, test a negative or invalid input and require an explicit failure.
For 9 7 tree ensembles and calibration, inspect whether rounding changes the sign of the final quantity.
For 9 7 tree ensembles and calibration, preserve the unrounded intermediate value in the notebook output.
For 9 7 tree ensembles and calibration, compare the implementation with a second independently written calculation.
For 9 7 tree ensembles and calibration, report the tolerance before comparing floating-point values.
For 9 7 tree ensembles and calibration, record the random seed only when a random draw is actually used.
For 9 7 tree ensembles and calibration, document the sample frequency and timezone in the experiment metadata.
For 9 7 tree ensembles and calibration, distinguish a model assumption from a fact observed in data.
For 9 7 tree ensembles and calibration, explain which failure mode would make the formula economically misleading.
For 9 7 tree ensembles and calibration, add a sensitivity row for a small positive perturbation.
For 9 7 tree ensembles and calibration, add a sensitivity row for a small negative perturbation.
For 9 7 tree ensembles and calibration, verify that units remain consistent after annualization or rescaling.
For 9 7 tree ensembles and calibration, state whether dependence between observations changes the uncertainty calculation.
For 9 7 tree ensembles and calibration, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 7 tree ensembles and calibration, identify a possible survivorship path and the universe check that blocks it.
For 9 7 tree ensembles and calibration, state what synthetic data can test and what it cannot establish.
For 9 7 tree ensembles and calibration, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 7 tree ensembles and calibration, write one unit test for a known analytical value.
For 9 7 tree ensembles and calibration, write one invariant test for a boundary or conservation relationship.
For 9 7 tree ensembles and calibration, write one negative test for malformed input.
For 9 7 tree ensembles and calibration, store the configuration hash beside the output artifact.
For 9 7 tree ensembles and calibration, reproduce the calculation from a clean checkout before interpreting it.
For 9 7 tree ensembles and calibration, finish by stating the evidence threshold required for a stronger claim.
