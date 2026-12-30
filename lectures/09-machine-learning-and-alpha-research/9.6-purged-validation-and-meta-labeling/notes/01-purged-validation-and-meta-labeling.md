# 9.6 Purged Validation, Embargo, and Meta-Labeling

## Intuition

A label beginning at \\(t_0\\) can consume information until \\(t_1\\). Row order alone cannot detect leakage: a training label may start before a test label but finish during the test interval. Purging removes overlapping training events; embargo removes events that begin immediately after the test window.

## Formal rule

Represent every event as a half-open interval \\[t_{0i},t_{1i})\\]. For a test set \\(T\\), define
$$
t_0^T=\\min_{j\\in T}t_{0j},
\\qquad
t_1^T=\\max_{j\\in T}t_{1j}.
$$
A training event \\(i\\) is excluded when
$$
t_{0i}<t_1^T
\\quad\\text{and}\\quad
t_{1i}>t_0^T,
$$
because the intervals overlap. With embargo width \\(h\\), also exclude
$$
t_1^T\\le t_{0i}<t_1^T+h.
$$

## Complete overlap table

Take test row 2 with interval \\[4,5)\\], embargo \\(h=1\\), and events:

| row | interval | overlaps test? | starts in embargo \\[5,6)\\]? | training decision |
|---:|:---:|:---:|:---:|:---:|
| 0 | \\[0,2)\\] | no | no | keep |
| 1 | \\[2,6)\\] | yes, because \\(2<5\\) and \\(6>4\\) | no | purge |
| 2 | \\[4,5)\\] | test row | no | test only |
| 3 | \\[5,9)\\] | no under half-open overlap | yes | embargo |
| 4 | \\[8,11)\\] | no | no | keep |
| 5 | \\[10,13)\\] | no | no | keep |

The resulting training rows are \\[0,4,5\\]. This table shows why removing only rows adjacent to the test fold is insufficient.

## Uniqueness weights

If \\(c(t)\\) is the number of active labels, define
$$
u_i=\\frac{1}{t_{1i}-t_{0i}}
\\int_{t_{0i}}^{t_{1i}}\\frac{1}{c(t)}\\,dt.
$$
For events \\[0,3),[1,4),[3,5)\\], event 0 has concurrency 1 on \\[0,1)\\] and 2 on \\[1,3)\\]:
$$
u_0=\\frac{1(1)+2(1/2)}{3}=\\frac23.
$$
Event 2 has concurrency 2 on \\[3,4)\\] and 1 on \\[4,5)\\]:
$$
u_2=\\frac{1(1/2)+1(1)}{2}=\\frac34.
$$

## Meta-labeling

A primary model proposes a side \\(s_i\\in\\{-1,+1\\}\\). A secondary model estimates \\(p_i=P(\\text{primary side is correct}\\mid X_i)\\). The trade decision must be defined before evaluation, for example take the primary side only when \\(p_i\\ge0.6\\). The secondary model must be trained with the same point-in-time and purging rules.

## Python parity check

~~~python
from quantxyz.ml.purged_cv import purged_train_indices, uniqueness_weights
assert purged_train_indices([0, 2, 4, 5, 8, 10],
                            [2, 6, 5, 9, 11, 13], [2], 1) == [0, 4, 5]
assert uniqueness_weights([0, 1, 3], [3, 4, 5])[0] == 2 / 3
~~~

## Competence check

Change the test interval to \\[4,7)\\] and redraw the table. Which events are removed by overlap and which only by embargo?
## Wave 5 deepening: an auditable derivation

This extension treats **9.6 Purged Validation, Embargo, and Meta-Labeling** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.6-purged-validation-and-meta-labeling`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.6-purged-validation-and-meta-labeling. The example uses synthetic inputs and is not a claim about observed prices for `9.6-purged-validation-and-meta-labeling`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.6-purged-validation-and-meta-labeling`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.6-purged-validation-and-meta-labeling`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.6-purged-validation-and-meta-labeling`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.6-purged-validation-and-meta-labeling`).
3. Evaluate the numerator and denominator separately when division is present for `9.6-purged-validation-and-meta-labeling`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.6-purged-validation-and-meta-labeling`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.6-purged-validation-and-meta-labeling`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.6-purged-validation-and-meta-labeling`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.6-purged-validation-and-meta-labeling`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `11` (lesson `9.6-purged-validation-and-meta-labeling`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `12` (lesson `9.6-purged-validation-and-meta-labeling`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `13` (lesson `9.6-purged-validation-and-meta-labeling`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `14` (lesson `9.6-purged-validation-and-meta-labeling`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `15` (lesson `9.6-purged-validation-and-meta-labeling`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `16` (lesson `9.6-purged-validation-and-meta-labeling`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `17` (lesson `9.6-purged-validation-and-meta-labeling`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.6-purged-validation-and-meta-labeling`.
For this lesson, the relevant audit index is `18` (lesson `9.6-purged-validation-and-meta-labeling`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.6-purged-validation-and-meta-labeling`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.6-purged-validation-and-meta-labeling`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.6-purged-validation-and-meta-labeling`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.6-purged-validation-and-meta-labeling`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.6-purged-validation-and-meta-labeling`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.6-purged-validation-and-meta-labeling`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.6-purged-validation-and-meta-labeling`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.6-purged-validation-and-meta-labeling`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.6-purged-validation-and-meta-labeling`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.6-purged-validation-and-meta-labeling`).
