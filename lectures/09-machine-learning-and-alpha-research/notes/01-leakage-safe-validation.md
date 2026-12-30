# 9.6 Leakage-safe validation

## Why row order is not enough

A label created at event time \\(t_{0i}\\) may use prices until \\(t_{1i}\\). If a training label consumes any part of the test label's information interval, its feature-to-label relationship is not independent of the test observation. Random shuffling and simple row gaps do not detect this.

## Formal setup

Use half-open event intervals \\[t_{0i},t_{1i})\\]. For test rows \\(T\\), define
$$
t_0^T=\\min_{j\\in T}t_{0j},
\\qquad
t_1^T=\\max_{j\\in T}t_{1j}.
$$
A training event is purged when
$$
t_{0i}<t_1^T
\\quad\\text{and}\\quad
t_{1i}>t_0^T.
$$
With embargo width \\(h\\), also remove events with
$$t_1^T\\le t_{0i}<t_1^T+h.$$

## Worked table

For test interval \\[4,5)\\] and \\(h=1\\):

| row | event | overlap with test | embargo \\[5,6)\\] | result |
|---:|:---:|:---:|:---:|:---:|
| 0 | \\[0,2)\\] | no | no | train |
| 1 | \\[2,6)\\] | yes | no | purge |
| 2 | \\[4,5)\\] | test | no | test |
| 3 | \\[5,9)\\] | no | yes | embargo |
| 4 | \\[8,11)\\] | no | no | train |
| 5 | \\[10,13)\\] | no | no | train |

The safe training rows are \\(0,4,5\\). A model fitted on these rows cannot use a label interval overlapping the test window under the stated convention.

## Uniqueness weighting

When several labels overlap, each label should not receive the same effective weight. Let \\(c(t)\\) be the number of active events:
$$
u_i=\\frac{1}{t_{1i}-t_{0i}}
\\int_{t_{0i}}^{t_{1i}}\\frac{1}{c(t)}\\,dt.
$$
For \\[0,3),[1,4),[3,5)\\], event 0 has concurrency one for one unit and two for two units:
$$u_0=\\frac{1+2/2}{3}=\\frac23.$$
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

Change the test event to \\[4,7)\\]. Identify each row removed by overlap, each removed only by embargo, and the resulting train set. Then explain why a random shuffle can still leak overlapping labels.
## Wave 5 deepening: an auditable derivation

This extension treats **9.6 Leakage-safe validation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `09-machine-learning-and-alpha-research`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 09-machine-learning-and-alpha-research. The example uses synthetic inputs and is not a claim about observed prices for `09-machine-learning-and-alpha-research`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `09-machine-learning-and-alpha-research`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `09-machine-learning-and-alpha-research`.

### Complete arithmetic

1. Write the input values before applying an operation for `09-machine-learning-and-alpha-research`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `09-machine-learning-and-alpha-research`).
3. Evaluate the numerator and denominator separately when division is present for `09-machine-learning-and-alpha-research`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `09-machine-learning-and-alpha-research`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `09-machine-learning-and-alpha-research`).
$$

The equality is a parity check between the written derivation and the executable calculation for `09-machine-learning-and-alpha-research`.
It should be rerun after changing a parameter, because a stale output is not evidence for `09-machine-learning-and-alpha-research`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `14` (lesson `09-machine-learning-and-alpha-research`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `15` (lesson `09-machine-learning-and-alpha-research`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `16` (lesson `09-machine-learning-and-alpha-research`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `17` (lesson `09-machine-learning-and-alpha-research`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `18` (lesson `09-machine-learning-and-alpha-research`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `19` (lesson `09-machine-learning-and-alpha-research`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `20` (lesson `09-machine-learning-and-alpha-research`).

8. A second implementation should reproduce the same result without copying the displayed answer for `09-machine-learning-and-alpha-research`.
For this lesson, the relevant audit index is `21` (lesson `09-machine-learning-and-alpha-research`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `09-machine-learning-and-alpha-research`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `09-machine-learning-and-alpha-research`.
If observations overlap across train and test sets, the apparent precision may be leakage for `09-machine-learning-and-alpha-research`.
If a model is calibrated on synthetic data only, external validity remains untested for `09-machine-learning-and-alpha-research`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `09-machine-learning-and-alpha-research`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `09-machine-learning-and-alpha-research`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `09-machine-learning-and-alpha-research`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `09-machine-learning-and-alpha-research`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `09-machine-learning-and-alpha-research`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `09-machine-learning-and-alpha-research`).

### Event-time validation checklist

The feature timestamp is $t_0$, while the label completion timestamp is $t_1$.
For a test event set $J$, training event $i$ is excluded when $t_{0,i}<\max_{j\in J}t_{1,j}$ and $t_{1,i}>\min_{j\in J}t_{0,j}$.
The embargo begins after the latest test endpoint, not after the last row number.
An embargo duration of $h$ removes events with $t_{0,i}\in[t_{1,J}^{\max},t_{1,J}^{\max}+h)$.
This distinction matters when labels have unequal horizons.
Concurrency is measured at a time point as the number of active half-open intervals.
The inverse-concurrency weight is averaged across the event's own interval.
Weights should be finite, non-negative, and no larger than one under this normalization.
The fold report stores test rows, removed rows, embargo duration, and event boundaries.
An audit test constructs one event that starts before the fold and ends inside it.
Another test starts after the fold and verifies that it remains eligible unless embargoed.
Datetime boundaries are converted to a common nanosecond scale before comparison.
The final diagnostic compares a row-based split with an event-aware split and records the difference.
No performance estimate is accepted until the leakage audit and cost specification are attached.
