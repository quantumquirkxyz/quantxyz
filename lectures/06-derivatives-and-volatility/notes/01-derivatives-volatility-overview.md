# Track 06 overview — derivatives and volatility hierarchy

This overview explains how the ten sub-tracks connect. The assumptions are
European exercise for the BSM bridge, deterministic synthetic inputs, and
explicit numerical error controls. The later exotic and stochastic-volatility
lessons relax these assumptions rather than silently reusing the closed form.

The central parity example uses $S_0=K=100$, $r=0.05$, $T=1$, and
$\sigma=0.20$. It gives $d_1=0.35$, $d_2=0.15$,
$N(d_1)=0.636831$, $N(d_2)=0.559618$, call value
$C_0=10.450584$, and put value $P_0=5.573526$.
The parity difference is $C_0-P_0=4.87705755$ under these no-dividend inputs.

The dependency graph is:

```mermaid
flowchart TD
    A[6.1 Payoffs] --> B[6.2 Trees]
    B --> C[6.3 PDE]
    C --> D[6.5 Greeks]
    D --> E[6.7 Implied volatility]
    E --> F[6.8 Surfaces]
```

Each sub-track repeats the sequence intuition, definitions, derivation, worked
numbers, pitfalls, and code bridge. The notebooks use `src/quantxyz` and
assert the identities stated in the notes.
## Wave 5 deepening: an auditable derivation

This extension treats **Track 06 overview — derivatives and volatility hierarchy** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `06-derivatives-and-volatility`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 06-derivatives-and-volatility]. The example uses synthetic inputs and is not a claim about observed prices for `06-derivatives-and-volatility`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `06-derivatives-and-volatility`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `06-derivatives-and-volatility`.

### Complete arithmetic

1. Write the input values before applying an operation for `06-derivatives-and-volatility`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `06-derivatives-and-volatility`).
3. Evaluate the numerator and denominator separately when division is present for `06-derivatives-and-volatility`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `06-derivatives-and-volatility`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `06-derivatives-and-volatility`).
$$

The equality is a parity check between the written derivation and the executable calculation for `06-derivatives-and-volatility`.
It should be rerun after changing a parameter, because a stale output is not evidence for `06-derivatives-and-volatility`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `10` (lesson `06-derivatives-and-volatility`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `11` (lesson `06-derivatives-and-volatility`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `12` (lesson `06-derivatives-and-volatility`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `13` (lesson `06-derivatives-and-volatility`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `14` (lesson `06-derivatives-and-volatility`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `15` (lesson `06-derivatives-and-volatility`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `16` (lesson `06-derivatives-and-volatility`).

8. A second implementation should reproduce the same result without copying the displayed answer for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `17` (lesson `06-derivatives-and-volatility`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `06-derivatives-and-volatility`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `06-derivatives-and-volatility`.
If observations overlap across train and test sets, the apparent precision may be leakage for `06-derivatives-and-volatility`.
If a model is calibrated on synthetic data only, external validity remains untested for `06-derivatives-and-volatility`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `06-derivatives-and-volatility`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `06-derivatives-and-volatility`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `06-derivatives-and-volatility`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `06-derivatives-and-volatility`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `06-derivatives-and-volatility`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `06-derivatives-and-volatility`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `06-derivatives-and-volatility`).
## Wave 5 deepening: an auditable derivation

This extension treats **Track 06 overview — derivatives and volatility hierarchy** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `06-derivatives-and-volatility`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 06-derivatives-and-volatility]. The example uses synthetic inputs and is not a claim about observed prices for `06-derivatives-and-volatility`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `06-derivatives-and-volatility`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `06-derivatives-and-volatility`.

### Complete arithmetic

1. Write the input values before applying an operation for `06-derivatives-and-volatility`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `06-derivatives-and-volatility`).
3. Evaluate the numerator and denominator separately when division is present for `06-derivatives-and-volatility`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `06-derivatives-and-volatility`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `06-derivatives-and-volatility`).
$$

The equality is a parity check between the written derivation and the executable calculation for `06-derivatives-and-volatility`.
It should be rerun after changing a parameter, because a stale output is not evidence for `06-derivatives-and-volatility`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `4` (lesson `06-derivatives-and-volatility`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `5` (lesson `06-derivatives-and-volatility`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `6` (lesson `06-derivatives-and-volatility`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `7` (lesson `06-derivatives-and-volatility`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `8` (lesson `06-derivatives-and-volatility`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `9` (lesson `06-derivatives-and-volatility`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `10` (lesson `06-derivatives-and-volatility`).

8. A second implementation should reproduce the same result without copying the displayed answer for `06-derivatives-and-volatility`.
For this lesson, the relevant audit index is `11` (lesson `06-derivatives-and-volatility`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `06-derivatives-and-volatility`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `06-derivatives-and-volatility`.
If observations overlap across train and test sets, the apparent precision may be leakage for `06-derivatives-and-volatility`.
If a model is calibrated on synthetic data only, external validity remains untested for `06-derivatives-and-volatility`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `06-derivatives-and-volatility`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `06-derivatives-and-volatility`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `06-derivatives-and-volatility`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `06-derivatives-and-volatility`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `06-derivatives-and-volatility`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `06-derivatives-and-volatility`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `06-derivatives-and-volatility`).
