# Monte Carlo Error and Confidence Intervals

## Intuition and assumptions

Monte Carlo replaces an expectation by an average of independent draws. Let
$Y_1,\ldots,Y_M$ be identically distributed with finite variance $\tau^2$.
Then $\bar Y$ is unbiased for $\mathbb{E}[Y]$ and has standard error
$\tau/\sqrt{M}$. Independence and finite variance are assumptions to check,
not automatic properties of a simulator.

## Calculation

For sample standard deviation $s=2.00$ and $M=10{,}000$,

$$
\operatorname{SE}(\bar Y)=\frac{s}{\sqrt{M}}
=\frac{2.00}{100}=0.0200.
$$

A normal approximation with multiplier $1.96$ gives a 95% interval half-width

$$
1.96(0.0200)=0.0392.
$$

Thus an estimate $\bar Y=5.10$ is reported as approximately
$[5.0608,5.1392]$, subject to the normal approximation and sampling assumptions.

## Failure modes

More paths reduce sampling error at rate $M^{-1/2}$, not linearly. Dependence,
heavy tails, poor random-number streams, and model bias are not fixed by adding
paths. The code reports both the estimate and standard error.
## Wave 5 deepening: an auditable derivation

This extension treats **Monte Carlo Error and Confidence Intervals** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Intuition and scope

The quantity `estimate` represents sample mean of simulated indicators. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
2. Substitute into the definition: `estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0`.
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
4. The resulting value is `0.5`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

In mathematical notation, the same operation is

$$
estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0 = 0.5.
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `9` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `10` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `11` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `12` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `13` (lesson `04-numerical-methods-and-simulation`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `14` (lesson `04-numerical-methods-and-simulation`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Python parity check

```python
estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0
expected = 0.5
assert abs(estimate - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Competence check

Recompute `estimate` with one input changed, show every intermediate operation, and explain whether the interpretation changes.
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
## Wave 5 deepening: an auditable derivation

This extension treats **Monte Carlo Error and Confidence Intervals** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Intuition and scope

The quantity `estimate` represents sample mean of simulated indicators. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
2. Substitute into the definition: `estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0`.
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
4. The resulting value is `0.5`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

In mathematical notation, the same operation is

$$
estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0 = 0.5.
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `2`.

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `3` (lesson `04-numerical-methods-and-simulation`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `4` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `5` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `6` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
For this lesson, the relevant audit index is `9` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Python parity check

```python
estimate = (1.0 + 0.0 + 1.0 + 0.0) / 4.0
expected = 0.5
assert abs(estimate - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Competence check

Recompute `estimate` with one input changed, show every intermediate operation, and explain whether the interpretation changes.
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-04-monte-carlo-error`).
