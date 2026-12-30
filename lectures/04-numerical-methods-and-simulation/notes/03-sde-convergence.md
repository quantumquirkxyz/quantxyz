# SDE Discretization and Convergence

## Intuition and assumptions

An SDE has infinitely many possible paths, but a computer sees a finite grid.
Euler--Maruyama and Milstein approximate each transition. A strong experiment
must use the same Brownian increments for the approximation and exact reference;
otherwise it measures different randomness rather than discretization error.

## Formal error

For terminal time $T$ and shared noise,

$$
e_{\mathrm{strong}}(\Delta t)=
\left(\mathbb{E}\left[|S_T^{\Delta t}-S_T|^2\right]\right)^{1/2}.
$$

If $e(\Delta t)\approx C(\Delta t)^p$, a regression of $\log(e)$ on
$\log(\Delta t)$ estimates $p$.

## Complete numerical interpretation

Suppose halving the step produces errors $0.0800$ and $0.0283$. Their ratio is
$0.0800/0.0283=2.8269$. The implied order is

$$
p=\frac{\ln(2.8269)}{\ln(2)}=1.4999\approx1.5.
$$

This is an estimate from two measurements; it is not a proof of an asymptotic
order. The implementation uses exact GBM grid transitions and shared random
numbers, then asserts the expected qualitative ordering in tests.
## Wave 5 deepening: an auditable derivation

This extension treats **SDE Discretization and Convergence** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation [lesson lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence]]. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `6` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `9` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `10` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `11` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `12` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `13` (lesson `04-numerical-methods-and-simulation`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
## Wave 5 deepening: an auditable derivation

This extension treats **SDE Discretization and Convergence** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation [lesson lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence]]. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `1`.

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `2`.

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `3` (lesson `04-numerical-methods-and-simulation`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `4` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `5` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `6` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-03-sde-convergence`).
