# 9.2 Regularization and the Bias–Variance Trade-off

## Intuition

Regularization deliberately accepts bias to reduce estimator variance. In a high-dimensional alpha search, this trade-off is useful only when the penalty is selected using information available before the evaluation period.

## Definition

Ridge regression solves

$$
\hat\beta_\lambda
=\arg\min_\beta \left\{\|y-X\beta\|_2^2+\lambda\|\beta\|_2^2\right\},
\qquad \lambda\ge0.
$$

Differentiating gives $X^\top X+\lambda I)\hat\beta=X^\top y$.

## Full derivation

For one feature $x=2$, one target $y=4$, and $\lambda=1$:

$$
f(b)=(4-2b)^2+b^2
=16-16b+5b^2.
$$

Then

$$
f'(b)=-16+10b=0
\quad\Longrightarrow\quad
\hat b=\frac{16}{10}=1.6.
$$

The unpenalized solution is $4/2=2$, so the penalty pulls the coefficient toward zero. The objective at the ridge solution is $(4-3.2)^2+1.6^2=0.64+2.56=3.20$.

For a scalar estimator $\hat\theta$ with bias $B$ and variance $V$, squared error decomposes as

$$
\mathbb E[(\hat\theta-\theta)^2]=V+B^2.
$$

This identity does not say that more regularization is always better; it says what must be measured.

## Python parity check

~~~python
from quantxyz.ml.regularization import ridge_scalar

estimate = ridge_scalar(2.0, 4.0, 1.0)
assert estimate == 1.6
~~~

## Research controls

Standardize features using the training fold only. Tune $\lambda$ inside a nested or purged validation procedure. Never compare a regularized model with a baseline using a test set that influenced the penalty.

## Competence check

Compute the scalar solution for $\lambda=3$ and verify that it is closer to zero than 1.6.

## Beginner bridge for 9.2 Regularization and the Bias–Variance Trade-off

The lesson on 9 2 regularization and the bias variance trade off asks which observable or state variable is being measured.
For 9 2 regularization and the bias variance trade off, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 2 regularization and the bias variance trade off should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 2 regularization and the bias variance trade off] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 2 regularization and the bias variance trade off, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 2 regularization and the bias variance trade off connected to the research question.

### Numerical bridge

For 9 2 regularization and the bias variance trade off, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 9 2 regularization and the bias variance trade off is one unit, while the relative change is $1/4=0.2500$.
For 9 2 regularization and the bias variance trade off, this distinction matters whenever scale or units affect interpretation.

For 9 2 regularization and the bias variance trade off, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 9 2 regularization and the bias variance trade off, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 2 regularization and the bias variance trade off is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 2 regularization and the bias variance trade off, record the sampling frequency and timezone before calculating.
For 9 2 regularization and the bias variance trade off, record whether observations are synthetic, historical, or live.
For 9 2 regularization and the bias variance trade off, state whether parameters are known, estimated, or calibrated.
For 9 2 regularization and the bias variance trade off, state which data were available at the decision timestamp.
For 9 2 regularization and the bias variance trade off, declare the currency, unit scale, and annualization convention.
For 9 2 regularization and the bias variance trade off, distinguish a conditional model statement from an empirical claim.
For 9 2 regularization and the bias variance trade off, write the boundary case that should be true at zero exposure.
For 9 2 regularization and the bias variance trade off, write the perturbation whose direction has a known interpretation.
For 9 2 regularization and the bias variance trade off, store the configuration and random seed when randomness is used.
For 9 2 regularization and the bias variance trade off, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 2 regularization and the bias variance trade off | Failure signal | 9 2 regularization and the bias variance trade off |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 2 regularization and the bias variance trade off |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 2 regularization and the bias variance trade off |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 2 regularization and the bias variance trade off |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 2 regularization and the bias variance trade off |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 2 regularization and the bias variance trade off |

### Implementation bridge

For 9 2 regularization and the bias variance trade off, connect the equation to the matching function under `src/quantxyz/`.
For 9 2 regularization and the bias variance trade off, test one analytical value and one invalid input. For 9 2 regularization and the bias variance trade off, compare
the library output with an independently written reference, not a copied expression.
For 9 2 regularization and the bias variance trade off, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 2 regularization and the bias variance trade off, a plausible result can still fail because the sample was revised after
the decision time. For 9 2 regularization and the bias variance trade off, dependence can invalidate an independent-error
formula. For 9 2 regularization and the bias variance trade off, omitted fees or constraints can reverse an economic conclusion.
For 9 2 regularization and the bias variance trade off, a calibrated parameter can fit the sample while failing out of sample.
For 9 2 regularization and the bias variance trade off, synthetic data can verify a code path but cannot prove a market edge.
For 9 2 regularization and the bias variance trade off, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 2 regularization and the bias variance trade off, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 2 regularization and the bias variance trade off, recompute the example after increasing the reference input by 10%.
For 9 2 regularization and the bias variance trade off, explain whether the absolute and relative conclusions agree. For
9 2 regularization and the bias variance trade off, add a test for the zero-input boundary and one test for a non-finite value.
For 9 2 regularization and the bias variance trade off, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.2 Regularization and the Bias–Variance Trade-off

For 9 2 regularization and the bias variance trade off, calculate the output with the reference input and write the unit beside the result.
For 9 2 regularization and the bias variance trade off, repeat the calculation after increasing the first input by one percent.
For 9 2 regularization and the bias variance trade off, compare the absolute response with the response measured in relative units.
For 9 2 regularization and the bias variance trade off, identify the parameter that controls scale and the parameter that controls direction.
For 9 2 regularization and the bias variance trade off, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 2 regularization and the bias variance trade off, verify that the data timestamp precedes the decision timestamp.
For 9 2 regularization and the bias variance trade off, test a zero-exposure case and record the expected limiting value.
For 9 2 regularization and the bias variance trade off, test a negative or invalid input and require an explicit failure.
For 9 2 regularization and the bias variance trade off, inspect whether rounding changes the sign of the final quantity.
For 9 2 regularization and the bias variance trade off, preserve the unrounded intermediate value in the notebook output.
For 9 2 regularization and the bias variance trade off, compare the implementation with a second independently written calculation.
For 9 2 regularization and the bias variance trade off, report the tolerance before comparing floating-point values.
For 9 2 regularization and the bias variance trade off, record the random seed only when a random draw is actually used.
For 9 2 regularization and the bias variance trade off, document the sample frequency and timezone in the experiment metadata.
For 9 2 regularization and the bias variance trade off, distinguish a model assumption from a fact observed in data.
For 9 2 regularization and the bias variance trade off, explain which failure mode would make the formula economically misleading.
For 9 2 regularization and the bias variance trade off, add a sensitivity row for a small positive perturbation.
For 9 2 regularization and the bias variance trade off, add a sensitivity row for a small negative perturbation.
For 9 2 regularization and the bias variance trade off, verify that units remain consistent after annualization or rescaling.
For 9 2 regularization and the bias variance trade off, state whether dependence between observations changes the uncertainty calculation.
For 9 2 regularization and the bias variance trade off, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 2 regularization and the bias variance trade off, identify a possible survivorship path and the universe check that blocks it.
For 9 2 regularization and the bias variance trade off, state what synthetic data can test and what it cannot establish.
For 9 2 regularization and the bias variance trade off, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 2 regularization and the bias variance trade off, write one unit test for a known analytical value.
For 9 2 regularization and the bias variance trade off, write one invariant test for a boundary or conservation relationship.
For 9 2 regularization and the bias variance trade off, write one negative test for malformed input.
For 9 2 regularization and the bias variance trade off, store the configuration hash beside the output artifact.
For 9 2 regularization and the bias variance trade off, reproduce the calculation from a clean checkout before interpreting it.
For 9 2 regularization and the bias variance trade off, finish by stating the evidence threshold required for a stronger claim.
