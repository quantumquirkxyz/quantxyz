# 7.1 Bond price, duration, and convexity

## Intuition

A fixed-coupon bond is a list of future cash flows. Its price is the present
value of those cash flows. Duration measures first-order sensitivity to yield;
convexity measures the leading curvature correction.

## Definitions and assumptions

For cash flow $CF_t$ at time $t$ and continuously compounded yield $y$,

$$P(y)=\sum_{t=1}^{n}CF_t e^{-yt}.$$

We assume annual periods, no default, no tax, and a flat continuously
compounded curve.

## Derivation

Differentiate term by term:

$$
\frac{dP}{dy}=\sum_{t=1}^{n}(-t)CF_t e^{-yt}.
$$

Divide by $P$ and define Macaulay duration

$$D_M=\frac{\sum_t tCF_te^{-yt}}{P}.
$$

Then $dP/dy=-PD_M$. The second derivative is

$$
\frac{d^2P}{dy^2}=\sum_t t^2CF_te^{-yt},
$$

which gives convexity $K=P^{-1}d^2P/dy^2$ and the approximation

$$
\Delta P\approx-PD_M\Delta y+\frac12PK(\Delta y)^2.
$$

## Worked numbers

Take a two-year bond with $CF_1=5$, $CF_2=105$, and $y=0.04$.

$$
PV_1=5e^{-0.04}=4.803947,
\qquad PV_2=105e^{-0.08}=96.927217,
$$

so $P=101.731164$. The duration numerator is

$$
1(4.803947)+2(96.927217)=198.658381,
$$

and $D_M=198.658381/101.731164=1.952778$. A yield increase of
$\Delta y=0.001$ predicts $\Delta P\approx-0.1986$ before the convexity
correction.

## Pitfalls and bridge

Duration depends on the cash-flow and discount convention. DV01 is a money
sensitivity, not a percentage sensitivity. The notebook recomputes the cash
flows and compares the approximation with exact repricing.

## Beginner bridge for 7.1 Bond price, duration, and convexity

The lesson on 7 1 bond price duration and convexity asks which observable or state variable is being measured.
For 7 1 bond price duration and convexity, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 1 bond price duration and convexity should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 1 bond price duration and convexity] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 1 bond price duration and convexity, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 1 bond price duration and convexity connected to the research question.

### Numerical bridge

For 7 1 bond price duration and convexity, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for 7 1 bond price duration and convexity is one unit, while the relative change is $1/6=0.1667$.
For 7 1 bond price duration and convexity, this distinction matters whenever scale or units affect interpretation.

For 7 1 bond price duration and convexity, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For 7 1 bond price duration and convexity, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 1 bond price duration and convexity is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 1 bond price duration and convexity, record the sampling frequency and timezone before calculating.
For 7 1 bond price duration and convexity, record whether observations are synthetic, historical, or live.
For 7 1 bond price duration and convexity, state whether parameters are known, estimated, or calibrated.
For 7 1 bond price duration and convexity, state which data were available at the decision timestamp.
For 7 1 bond price duration and convexity, declare the currency, unit scale, and annualization convention.
For 7 1 bond price duration and convexity, distinguish a conditional model statement from an empirical claim.
For 7 1 bond price duration and convexity, write the boundary case that should be true at zero exposure.
For 7 1 bond price duration and convexity, write the perturbation whose direction has a known interpretation.
For 7 1 bond price duration and convexity, store the configuration and random seed when randomness is used.
For 7 1 bond price duration and convexity, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 1 bond price duration and convexity | Failure signal | 7 1 bond price duration and convexity |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 1 bond price duration and convexity |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 1 bond price duration and convexity |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 1 bond price duration and convexity |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 1 bond price duration and convexity |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 1 bond price duration and convexity |

### Implementation bridge

For 7 1 bond price duration and convexity, connect the equation to the matching function under `src/quantxyz/`.
For 7 1 bond price duration and convexity, test one analytical value and one invalid input. For 7 1 bond price duration and convexity, compare
the library output with an independently written reference, not a copied expression.
For 7 1 bond price duration and convexity, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 1 bond price duration and convexity, a plausible result can still fail because the sample was revised after
the decision time. For 7 1 bond price duration and convexity, dependence can invalidate an independent-error
formula. For 7 1 bond price duration and convexity, omitted fees or constraints can reverse an economic conclusion.
For 7 1 bond price duration and convexity, a calibrated parameter can fit the sample while failing out of sample.
For 7 1 bond price duration and convexity, synthetic data can verify a code path but cannot prove a market edge.
For 7 1 bond price duration and convexity, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 1 bond price duration and convexity, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 1 bond price duration and convexity, recompute the example after increasing the reference input by 10%.
For 7 1 bond price duration and convexity, explain whether the absolute and relative conclusions agree. For
7 1 bond price duration and convexity, add a test for the zero-input boundary and one test for a non-finite value.
For 7 1 bond price duration and convexity, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.1 Bond price, duration, and convexity

For 7 1 bond price duration and convexity, calculate the output with the reference input and write the unit beside the result.
For 7 1 bond price duration and convexity, repeat the calculation after increasing the first input by one percent.
For 7 1 bond price duration and convexity, compare the absolute response with the response measured in relative units.
For 7 1 bond price duration and convexity, identify the parameter that controls scale and the parameter that controls direction.
For 7 1 bond price duration and convexity, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 1 bond price duration and convexity, verify that the data timestamp precedes the decision timestamp.
For 7 1 bond price duration and convexity, test a zero-exposure case and record the expected limiting value.
For 7 1 bond price duration and convexity, test a negative or invalid input and require an explicit failure.
For 7 1 bond price duration and convexity, inspect whether rounding changes the sign of the final quantity.
For 7 1 bond price duration and convexity, preserve the unrounded intermediate value in the notebook output.
For 7 1 bond price duration and convexity, compare the implementation with a second independently written calculation.
For 7 1 bond price duration and convexity, report the tolerance before comparing floating-point values.
For 7 1 bond price duration and convexity, record the random seed only when a random draw is actually used.
For 7 1 bond price duration and convexity, document the sample frequency and timezone in the experiment metadata.
For 7 1 bond price duration and convexity, distinguish a model assumption from a fact observed in data.
For 7 1 bond price duration and convexity, explain which failure mode would make the formula economically misleading.
For 7 1 bond price duration and convexity, add a sensitivity row for a small positive perturbation.
For 7 1 bond price duration and convexity, add a sensitivity row for a small negative perturbation.
For 7 1 bond price duration and convexity, verify that units remain consistent after annualization or rescaling.
For 7 1 bond price duration and convexity, state whether dependence between observations changes the uncertainty calculation.
For 7 1 bond price duration and convexity, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 1 bond price duration and convexity, identify a possible survivorship path and the universe check that blocks it.
For 7 1 bond price duration and convexity, state what synthetic data can test and what it cannot establish.
For 7 1 bond price duration and convexity, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 1 bond price duration and convexity, write one unit test for a known analytical value.
For 7 1 bond price duration and convexity, write one invariant test for a boundary or conservation relationship.
For 7 1 bond price duration and convexity, write one negative test for malformed input.
For 7 1 bond price duration and convexity, store the configuration hash beside the output artifact.
For 7 1 bond price duration and convexity, reproduce the calculation from a clean checkout before interpreting it.
For 7 1 bond price duration and convexity, finish by stating the evidence threshold required for a stronger claim.
