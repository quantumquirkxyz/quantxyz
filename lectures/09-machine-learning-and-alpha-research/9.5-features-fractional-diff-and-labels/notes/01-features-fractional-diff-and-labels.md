# 9.5 Features, Fractional Differentiation, and Triple-Barrier Labels

## Intuition

Feature construction changes the information available to a model. Labels must define an event horizon and stopping rule so that the target is reproducible and cannot silently use future observations.

## Fractional differentiation

For order $d$, the backward fractional-difference weights are

$$
w_0=1,\qquad
w_k=-w_{k-1}\frac{d-k+1}{k}.
$$

For $d=0.5$: $w_0=1$, $w_1=-0.5$, and $w_2=-0.5(-0.5)/2=0.125$. Truncating after two lags gives

$$
x_t^{(0.5)}=x_t-0.5x_{t-1}+0.125x_{t-2}.
$$

Truncation is a modelling choice and must be reported.

## Triple-barrier label

Starting from event time $t_0$, define upper return barrier $u>0$, lower barrier $l<0$, and a vertical horizon $t_1$. The label is +1 if the upper barrier is touched first, -1 if the lower barrier is touched first, and 0 if neither is touched before $t_1$.

For path returns $0,0.01,0.03$, upper barrier $u=0.02$, lower barrier $l=-0.02$:
- at the first observation, $0$ touches neither barrier;
- at the second, $0.01$ touches neither;
- at the third, $0.03\ge0.02$, so the upper barrier is first;
- therefore the label is $+1$.

## Python parity check

~~~python
import numpy as np
from quantxyz.ml.labeling import triple_barrier_label

assert triple_barrier_label(np.array([0.0, 0.01, 0.03]), 0.02, -0.02) == 1
~~~

## Leakage boundary

The feature timestamp must precede or equal the event start, while the label may consume prices through $t_1$. Any validation split must therefore use both $t_0$ and $t_1$, not only row order.

## Competence check

Calculate the truncated fractional feature for $x_{t-2}=100,x_{t-1}=101,x_t=103$, then state what changes if the lower barrier is hit at the second observation.

## Beginner bridge for 9.5 Features, Fractional Differentiation, and Triple-Barrier Labels

The lesson on 9 5 features fractional differentiation and triple barrier labels asks which observable or state variable is being measured.
For 9 5 features fractional differentiation and triple barrier labels, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 5 features fractional differentiation and triple barrier labels should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 5 features fractional differentiation and triple barrier labels] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 5 features fractional differentiation and triple barrier labels, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 5 features fractional differentiation and triple barrier labels connected to the research question.

### Numerical bridge

For 9 5 features fractional differentiation and triple barrier labels, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for 9 5 features fractional differentiation and triple barrier labels is one unit, while the relative change is $1/8=0.1250$.
For 9 5 features fractional differentiation and triple barrier labels, this distinction matters whenever scale or units affect interpretation.

For 9 5 features fractional differentiation and triple barrier labels, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For 9 5 features fractional differentiation and triple barrier labels, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 5 features fractional differentiation and triple barrier labels is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 5 features fractional differentiation and triple barrier labels, record the sampling frequency and timezone before calculating.
For 9 5 features fractional differentiation and triple barrier labels, record whether observations are synthetic, historical, or live.
For 9 5 features fractional differentiation and triple barrier labels, state whether parameters are known, estimated, or calibrated.
For 9 5 features fractional differentiation and triple barrier labels, state which data were available at the decision timestamp.
For 9 5 features fractional differentiation and triple barrier labels, declare the currency, unit scale, and annualization convention.
For 9 5 features fractional differentiation and triple barrier labels, distinguish a conditional model statement from an empirical claim.
For 9 5 features fractional differentiation and triple barrier labels, write the boundary case that should be true at zero exposure.
For 9 5 features fractional differentiation and triple barrier labels, write the perturbation whose direction has a known interpretation.
For 9 5 features fractional differentiation and triple barrier labels, store the configuration and random seed when randomness is used.
For 9 5 features fractional differentiation and triple barrier labels, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 5 features fractional differentiation and triple barrier labels | Failure signal | 9 5 features fractional differentiation and triple barrier labels |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 5 features fractional differentiation and triple barrier labels |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 5 features fractional differentiation and triple barrier labels |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 5 features fractional differentiation and triple barrier labels |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 5 features fractional differentiation and triple barrier labels |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 5 features fractional differentiation and triple barrier labels |

### Implementation bridge

For 9 5 features fractional differentiation and triple barrier labels, connect the equation to the matching function under `src/quantxyz/`.
For 9 5 features fractional differentiation and triple barrier labels, test one analytical value and one invalid input. For 9 5 features fractional differentiation and triple barrier labels, compare
the library output with an independently written reference, not a copied expression.
For 9 5 features fractional differentiation and triple barrier labels, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 5 features fractional differentiation and triple barrier labels, a plausible result can still fail because the sample was revised after
the decision time. For 9 5 features fractional differentiation and triple barrier labels, dependence can invalidate an independent-error
formula. For 9 5 features fractional differentiation and triple barrier labels, omitted fees or constraints can reverse an economic conclusion.
For 9 5 features fractional differentiation and triple barrier labels, a calibrated parameter can fit the sample while failing out of sample.
For 9 5 features fractional differentiation and triple barrier labels, synthetic data can verify a code path but cannot prove a market edge.
For 9 5 features fractional differentiation and triple barrier labels, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 5 features fractional differentiation and triple barrier labels, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 5 features fractional differentiation and triple barrier labels, recompute the example after increasing the reference input by 10%.
For 9 5 features fractional differentiation and triple barrier labels, explain whether the absolute and relative conclusions agree. For
9 5 features fractional differentiation and triple barrier labels, add a test for the zero-input boundary and one test for a non-finite value.
For 9 5 features fractional differentiation and triple barrier labels, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.5 Features, Fractional Differentiation, and Triple-Barrier Labels

For 9 5 features fractional differentiation and triple barrier labels, calculate the output with the reference input and write the unit beside the result.
For 9 5 features fractional differentiation and triple barrier labels, repeat the calculation after increasing the first input by one percent.
For 9 5 features fractional differentiation and triple barrier labels, compare the absolute response with the response measured in relative units.
For 9 5 features fractional differentiation and triple barrier labels, identify the parameter that controls scale and the parameter that controls direction.
For 9 5 features fractional differentiation and triple barrier labels, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 5 features fractional differentiation and triple barrier labels, verify that the data timestamp precedes the decision timestamp.
For 9 5 features fractional differentiation and triple barrier labels, test a zero-exposure case and record the expected limiting value.
For 9 5 features fractional differentiation and triple barrier labels, test a negative or invalid input and require an explicit failure.
For 9 5 features fractional differentiation and triple barrier labels, inspect whether rounding changes the sign of the final quantity.
For 9 5 features fractional differentiation and triple barrier labels, preserve the unrounded intermediate value in the notebook output.
For 9 5 features fractional differentiation and triple barrier labels, compare the implementation with a second independently written calculation.
For 9 5 features fractional differentiation and triple barrier labels, report the tolerance before comparing floating-point values.
For 9 5 features fractional differentiation and triple barrier labels, record the random seed only when a random draw is actually used.
For 9 5 features fractional differentiation and triple barrier labels, document the sample frequency and timezone in the experiment metadata.
For 9 5 features fractional differentiation and triple barrier labels, distinguish a model assumption from a fact observed in data.
For 9 5 features fractional differentiation and triple barrier labels, explain which failure mode would make the formula economically misleading.
For 9 5 features fractional differentiation and triple barrier labels, add a sensitivity row for a small positive perturbation.
For 9 5 features fractional differentiation and triple barrier labels, add a sensitivity row for a small negative perturbation.
For 9 5 features fractional differentiation and triple barrier labels, verify that units remain consistent after annualization or rescaling.
For 9 5 features fractional differentiation and triple barrier labels, state whether dependence between observations changes the uncertainty calculation.
For 9 5 features fractional differentiation and triple barrier labels, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 5 features fractional differentiation and triple barrier labels, identify a possible survivorship path and the universe check that blocks it.
For 9 5 features fractional differentiation and triple barrier labels, state what synthetic data can test and what it cannot establish.
For 9 5 features fractional differentiation and triple barrier labels, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 5 features fractional differentiation and triple barrier labels, write one unit test for a known analytical value.
For 9 5 features fractional differentiation and triple barrier labels, write one invariant test for a boundary or conservation relationship.
For 9 5 features fractional differentiation and triple barrier labels, write one negative test for malformed input.
For 9 5 features fractional differentiation and triple barrier labels, store the configuration hash beside the output artifact.
For 9 5 features fractional differentiation and triple barrier labels, reproduce the calculation from a clean checkout before interpreting it.
For 9 5 features fractional differentiation and triple barrier labels, finish by stating the evidence threshold required for a stronger claim.
