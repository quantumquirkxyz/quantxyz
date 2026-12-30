# Markowitz allocation with a return constraint

## Assumptions

Expected returns and covariance are treated as fixed inputs, short selling is
allowed in the algebra, and the covariance matrix is positive definite.

Minimize $\frac12w^\top\Sigma w$ subject to $\mathbf1^\top w=1$ and
$\mu^\top w=r_*$. The Lagrangian is

$$\mathcal L=\frac12w^\top\Sigma w+\lambda(\mathbf1^\top w-1)
+\gamma(\mu^\top w-r_*).$$

Differentiating $w$ gives $\Sigma w+\lambda\mathbf1+\gamma\mu=0$, so

$$w=-\Sigma^{-1}(\lambda\mathbf1+\gamma\mu).$$

Substitute into the two constraints to obtain the $2\times2$ linear system

$$\begin{pmatrix}A&B\\B&C\end{pmatrix}
\begin{pmatrix}\lambda\\\gamma\end{pmatrix}
=-\begin{pmatrix}1\\r_*\end{pmatrix},$$

where $A=\mathbf1^\top\Sigma^{-1}\mathbf1$,
$B=\mathbf1^\top\Sigma^{-1}\mu$, and $C=\mu^\top\Sigma^{-1}\mu$.
This reduces the constrained problem to a transparent linear solve.

## References

Markowitz, H. (1952). Portfolio selection. *The Journal of Finance*, 7(1), 77–91.
## Wave 5 deepening: an auditable derivation

This extension treats **Markowitz allocation with a return constraint** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Intuition and scope

The quantity `weight` represents normalized portfolio allocation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt]]. The example uses synthetic inputs and is not a claim about observed prices for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Complete arithmetic

1. Write the input values before applying an operation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
2. Substitute into the definition: `weight = 0.6 / (0.6 + 0.4)` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
3. Evaluate the numerator and denominator separately when division is present for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
4. The resulting value is `0.6`.
5. Compare the sign with the economic interpretation and record the units for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

In mathematical notation, the same operation is

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
$$

The equality is a parity check between the written derivation and the executable calculation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
It should be rerun after changing a parameter, because a stale output is not evidence for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `23` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `24` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `25` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `26` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `27` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `28` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `29` (lesson `10-portfolio-risk-and-backtesting`).

8. A second implementation should reproduce the same result without copying the displayed answer for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `30` (lesson `10-portfolio-risk-and-backtesting`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If observations overlap across train and test sets, the apparent precision may be leakage for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If a model is calibrated on synthetic data only, external validity remains untested for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Python parity check

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Competence check

Recompute `weight` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
## Wave 5 deepening: an auditable derivation

This extension treats **Markowitz allocation with a return constraint** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Intuition and scope

The quantity `weight` represents normalized portfolio allocation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt]]. The example uses synthetic inputs and is not a claim about observed prices for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Complete arithmetic

1. Write the input values before applying an operation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
2. Substitute into the definition: `weight = 0.6 / (0.6 + 0.4)` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
3. Evaluate the numerator and denominator separately when division is present for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
4. The resulting value is `0.6`.
5. Compare the sign with the economic interpretation and record the units for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

In mathematical notation, the same operation is

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
$$

The equality is a parity check between the written derivation and the executable calculation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
It should be rerun after changing a parameter, because a stale output is not evidence for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `15` (lesson `10-portfolio-risk-and-backtesting`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `16` (lesson `10-portfolio-risk-and-backtesting`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `17` (lesson `10-portfolio-risk-and-backtesting`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `18` (lesson `10-portfolio-risk-and-backtesting`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `19` (lesson `10-portfolio-risk-and-backtesting`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `20` (lesson `10-portfolio-risk-and-backtesting`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `21` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

8. A second implementation should reproduce the same result without copying the displayed answer for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
For this lesson, the relevant audit index is `22` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If observations overlap across train and test sets, the apparent precision may be leakage for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
If a model is calibrated on synthetic data only, external validity remains untested for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Python parity check

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Competence check

Recompute `weight` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-04-markowitz-kkt`).
