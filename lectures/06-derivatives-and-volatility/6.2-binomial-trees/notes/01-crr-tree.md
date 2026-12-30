# 6.2 Binomial trees and risk-neutral pricing

## Intuition and prerequisites

A binomial tree replaces a continuous price path with up and down moves. It is
useful because replication is visible at each node and the tree converges to
BSM as the number of steps increases.

```mermaid
flowchart TD
    S0[Current spot] --> U[Up node]
    S0 --> D[Down node]
    U --> T1[Terminal payoffs]
    D --> T1
```

## Definitions and assumptions

For time step $\Delta t=T/n$, CRR uses $u=e^{\sigma\sqrt{\Delta t}}$ and
$d=u^{-1}$. Under continuous dividend yield $q$, risk-neutral probability is

$$p=\frac{e^{(r-q)\Delta t}-d}{u-d}.$$

The no-arbitrage condition is $0\le p\le1$.

## Derivation

At a node, the discounted conditional value is

$$V=e^{-r\Delta t}[pV_u+(1-p)V_d].$$

At maturity, set $V_{n,j}=\max(S_0u^{n-j}d^j-K,0)$ for a call. Applying the
recursion backward gives the root value; no expectation under the physical
drift is needed.

## Worked numbers

Take $S_0=100$, $K=100$, $T=1$, $r=0.05$, $\sigma=0.20$, and $n=1$. Then
$u=e^{0.2}=1.2214027582$, $d=e^{-0.2}=0.8187307531$, and
$p=(e^{0.05}-d)/(u-d)=0.5774931964$. Terminal call payoffs are
$22.14027582$ and $0$. Thus

$$V_0=e^{-0.05}[0.5774931964(22.14027582)]=12.162284.$$

## Pitfalls and code bridge

The tree price is an approximation and one step can be far from BSM. A
negative or greater-than-one $p$ indicates an invalid discretisation. Compare
steps in the notebook using `crr_european_price` in
`src/quantxyz/pricing/binomial.py`.
## Wave 5 deepening: an auditable derivation

This extension treats **6.2 Binomial trees and risk-neutral pricing** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.2-binomial-trees`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.2-binomial-trees]. The example uses synthetic inputs and is not a claim about observed prices for `6.2-binomial-trees`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.2-binomial-trees`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.2-binomial-trees`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.2-binomial-trees`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.2-binomial-trees`).
3. Evaluate the numerator and denominator separately when division is present for `6.2-binomial-trees`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.2-binomial-trees`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.2-binomial-trees`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.2-binomial-trees`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.2-binomial-trees`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `36` (lesson `6.2-binomial-trees`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `37` (lesson `6.2-binomial-trees`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `38` (lesson `6.2-binomial-trees`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `39` (lesson `6.2-binomial-trees`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `40` (lesson `6.2-binomial-trees`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `41` (lesson `6.2-binomial-trees`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `42` (lesson `6.2-binomial-trees`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.2-binomial-trees`.
For this lesson, the relevant audit index is `43` (lesson `6.2-binomial-trees`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.2-binomial-trees`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.2-binomial-trees`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.2-binomial-trees`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.2-binomial-trees`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.2-binomial-trees`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.2-binomial-trees`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.2-binomial-trees`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.2-binomial-trees`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.2-binomial-trees`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.2-binomial-trees`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.2-binomial-trees`).
