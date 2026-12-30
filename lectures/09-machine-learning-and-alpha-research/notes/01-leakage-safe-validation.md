# 9.6 Leakage-safe validation

## Why row order is not enough

A label created at event time $t_{0i}$ may use prices until $t_{1i}$. If a training label consumes any part of the test label's information interval, its feature-to-label relationship is not independent of the test observation. Random shuffling and simple row gaps do not detect this.

## Formal setup

Use half-open event intervals $$t_{0i},t_{1i})$$. For test rows $T$, define
$$
t_0^T=\min_{j\in T}t_{0j},
\qquad
t_1^T=\max_{j\in T}t_{1j}.
$$
A training event is purged when
$$
t_{0i}<t_1^T
\quad\text{and}\quad
t_{1i}>t_0^T.
$$
With embargo width $h$, also remove events with
$$t_1^T\le t_{0i}<t_1^T+h.$$

## Worked table

For test interval $$4,5)$$ and $h=1$:

| row | event | overlap with test | embargo $$5,6)$$ | result |
|---:|:---:|:---:|:---:|:---:|
| 0 | $$0,2)$$ | no | no | train |
| 1 | $$2,6)$$ | yes | no | purge |
| 2 | $$4,5)$$ | test | no | test |
| 3 | $$5,9)$$ | no | yes | embargo |
| 4 | $$8,11)$$ | no | no | train |
| 5 | $$10,13)$$ | no | no | train |

The safe training rows are $0,4,5$. A model fitted on these rows cannot use a label interval overlapping the test window under the stated convention.

## Uniqueness weighting

When several labels overlap, each label should not receive the same effective weight. Let $c(t)$ be the number of active events:
$$
u_i=\frac{1}{t_{1i}-t_{0i}}
\int_{t_{0i}}^{t_{1i}}\frac{1}{c(t)}\,dt.
$$
For $$0,3),[1,4),[3,5)$$, event 0 has concurrency one for one unit and two for two units:
$$u_0=\frac{1+2/2}{3}=\frac23.$$
The implementation evaluates this integral exactly between sorted event boundaries.

## Feature and preprocessing discipline

Scaling, imputation, feature selection, and hyperparameter tuning must be fitted inside each training fold. The test fold is used once for the declared evaluation. A model can still overfit after purging through repeated research, so report the number of trials, the selection rule, and an independent holdout.

## Python parity check

~~~python
from quantxyz.ml.purged_cv import purged_train_indices, uniqueness_weights

train = purged_train_indices(
    [0, 2, 4, 5, 8, 10],
    [2, 6, 5, 9, 11, 13],
    [2],
    embargo=1,
)
assert train == [0, 4, 5]
assert uniqueness_weights([0, 1, 3], [3, 4, 5])[0] == 2 / 3
~~~

## Competence check

Change the test event to $$4,7)$$. Identify each row removed by overlap, each removed only by embargo, and the resulting train set. Then explain why a random shuffle can still leak overlapping labels.

## Beginner bridge for 9.6 Leakage-safe validation

The lesson on 9 6 leakage safe validation asks which observable or state variable is being measured.
For 9 6 leakage safe validation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 6 leakage safe validation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 6 leakage safe validation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 6 leakage safe validation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 6 leakage safe validation connected to the research question.

### Numerical bridge

For 9 6 leakage safe validation, use a reference input of 7 units and a perturbed input of 8 units.
The absolute change for 9 6 leakage safe validation is one unit, while the relative change is $1/7=0.1429$.
For 9 6 leakage safe validation, this distinction matters whenever scale or units affect interpretation.

For 9 6 leakage safe validation, the hand calculation is

$$
\Delta x=(8)-7=1.
$$

For 9 6 leakage safe validation, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 6 leakage safe validation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 6 leakage safe validation, record the sampling frequency and timezone before calculating.
For 9 6 leakage safe validation, record whether observations are synthetic, historical, or live.
For 9 6 leakage safe validation, state whether parameters are known, estimated, or calibrated.
For 9 6 leakage safe validation, state which data were available at the decision timestamp.
For 9 6 leakage safe validation, declare the currency, unit scale, and annualization convention.
For 9 6 leakage safe validation, distinguish a conditional model statement from an empirical claim.
For 9 6 leakage safe validation, write the boundary case that should be true at zero exposure.
For 9 6 leakage safe validation, write the perturbation whose direction has a known interpretation.
For 9 6 leakage safe validation, store the configuration and random seed when randomness is used.
For 9 6 leakage safe validation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 6 leakage safe validation | Failure signal | 9 6 leakage safe validation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 6 leakage safe validation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 6 leakage safe validation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 6 leakage safe validation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 6 leakage safe validation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 6 leakage safe validation |

### Implementation bridge

For 9 6 leakage safe validation, connect the equation to the matching function under `src/quantxyz/`.
For 9 6 leakage safe validation, test one analytical value and one invalid input. For 9 6 leakage safe validation, compare
the library output with an independently written reference, not a copied expression.
For 9 6 leakage safe validation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 6 leakage safe validation, a plausible result can still fail because the sample was revised after
the decision time. For 9 6 leakage safe validation, dependence can invalidate an independent-error
formula. For 9 6 leakage safe validation, omitted fees or constraints can reverse an economic conclusion.
For 9 6 leakage safe validation, a calibrated parameter can fit the sample while failing out of sample.
For 9 6 leakage safe validation, synthetic data can verify a code path but cannot prove a market edge.
For 9 6 leakage safe validation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 6 leakage safe validation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 6 leakage safe validation, recompute the example after increasing the reference input by 10%.
For 9 6 leakage safe validation, explain whether the absolute and relative conclusions agree. For
9 6 leakage safe validation, add a test for the zero-input boundary and one test for a non-finite value.
For 9 6 leakage safe validation, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.6 Leakage-safe validation

For 9 6 leakage safe validation, calculate the output with the reference input and write the unit beside the result.
For 9 6 leakage safe validation, repeat the calculation after increasing the first input by one percent.
For 9 6 leakage safe validation, compare the absolute response with the response measured in relative units.
For 9 6 leakage safe validation, identify the parameter that controls scale and the parameter that controls direction.
For 9 6 leakage safe validation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 6 leakage safe validation, verify that the data timestamp precedes the decision timestamp.
For 9 6 leakage safe validation, test a zero-exposure case and record the expected limiting value.
For 9 6 leakage safe validation, test a negative or invalid input and require an explicit failure.
For 9 6 leakage safe validation, inspect whether rounding changes the sign of the final quantity.
For 9 6 leakage safe validation, preserve the unrounded intermediate value in the notebook output.
For 9 6 leakage safe validation, compare the implementation with a second independently written calculation.
For 9 6 leakage safe validation, report the tolerance before comparing floating-point values.
For 9 6 leakage safe validation, record the random seed only when a random draw is actually used.
For 9 6 leakage safe validation, document the sample frequency and timezone in the experiment metadata.
For 9 6 leakage safe validation, distinguish a model assumption from a fact observed in data.
For 9 6 leakage safe validation, explain which failure mode would make the formula economically misleading.
For 9 6 leakage safe validation, add a sensitivity row for a small positive perturbation.
For 9 6 leakage safe validation, add a sensitivity row for a small negative perturbation.
For 9 6 leakage safe validation, verify that units remain consistent after annualization or rescaling.
For 9 6 leakage safe validation, state whether dependence between observations changes the uncertainty calculation.
For 9 6 leakage safe validation, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 6 leakage safe validation, identify a possible survivorship path and the universe check that blocks it.
For 9 6 leakage safe validation, state what synthetic data can test and what it cannot establish.
For 9 6 leakage safe validation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 6 leakage safe validation, write one unit test for a known analytical value.
For 9 6 leakage safe validation, write one invariant test for a boundary or conservation relationship.
For 9 6 leakage safe validation, write one negative test for malformed input.
For 9 6 leakage safe validation, store the configuration hash beside the output artifact.
For 9 6 leakage safe validation, reproduce the calculation from a clean checkout before interpreting it.
For 9 6 leakage safe validation, finish by stating the evidence threshold required for a stronger claim.
